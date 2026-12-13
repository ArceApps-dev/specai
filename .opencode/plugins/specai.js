/**
 * specai plugin for OpenCode.ai
 *
 * Injects specai bootstrap context via system prompt transform.
 * Overrides the built-in `skill` tool to load specai skills from our directory
 * without registering them in OpenCode's skill system (which would auto-generate
 * slash commands for every skill).
 * Does not register or configure agent roles, model profiles, or worker routing.
 */

import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const extractAndStripFrontmatter = (content) => {
  const match = content.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!match) return { frontmatter: {}, content };

  const frontmatterStr = match[1];
  const body = match[2];
  const frontmatter = {};

  for (const line of frontmatterStr.split('\n')) {
    const colonIdx = line.indexOf(':');
    if (colonIdx > 0) {
      const key = line.slice(0, colonIdx).trim();
      const value = line.slice(colonIdx + 1).trim().replace(/^["']|["']$/g, '');
      frontmatter[key] = value;
    }
  }

  return { frontmatter, content: body };
};

let _bootstrapCache = undefined;

export const SpecaiPlugin = async () => {
  const specaiSkillsDir = path.resolve(__dirname, '../../skills');
  const canonicalSkillsDir = fs.realpathSync(specaiSkillsDir);

  const resolveContainedSkillPath = (candidatePath) => {
    let realSkillPath;
    try {
      realSkillPath = fs.realpathSync(candidatePath);
    } catch {
      return null;
    }
    const rel = path.relative(canonicalSkillsDir, realSkillPath);
    if (!rel || rel === '..' || rel.startsWith(`..${path.sep}`) || path.isAbsolute(rel)) {
      return null;
    }
    return realSkillPath;
  };

  // Build the available skills catalog once at startup
  const specaiSkills = [];
  const specaiSkillPaths = new Map();
  for (const d of fs.readdirSync(specaiSkillsDir, { withFileTypes: true })) {
    if (!d.isDirectory()) continue;
    const candidatePath = path.join(specaiSkillsDir, d.name, 'SKILL.md');
    const realSkillPath = resolveContainedSkillPath(candidatePath);
    if (!realSkillPath) continue;
    const skillMd = fs.readFileSync(realSkillPath, 'utf8');
    const { frontmatter } = extractAndStripFrontmatter(skillMd);
    specaiSkills.push({ name: d.name, description: frontmatter.description || '' });
    specaiSkillPaths.set(d.name, candidatePath);
  }

  const skillsXml = specaiSkills
    .map(s => `  <skill>\n    <name>${s.name}</name>\n    <description>${s.description}</description>\n  </skill>`)
    .join('\n');

  const skillToolDescription = `Load a specialized skill when the task at hand matches one of the skills listed below.

Use this tool to inject the skill's instructions and resources into current conversation. The output may contain detailed workflow guidance as well as references to scripts, files, etc in the same directory as the skill.

The skill name must match one of the skills listed in your system prompt.

<available_skills>
${skillsXml}
</available_skills>`;

  const getBootstrapContent = () => {
    if (_bootstrapCache !== undefined) return _bootstrapCache;

    const skillPath = path.join(specaiSkillsDir, 'specai-bootstrap', 'SKILL.md');
    if (!fs.existsSync(skillPath)) {
      _bootstrapCache = null;
      return null;
    }

    const fullContent = fs.readFileSync(skillPath, 'utf8');
    const { content } = extractAndStripFrontmatter(fullContent);

    const langInstruction = 'Write documents (plans, tasks, designs, specs, changelogs, READMEs) in the same language the user is speaking. If the user writes in Spanish, write docs in Spanish. If English, write in English.';

    const toolMapping = `**Tool Mapping for OpenCode:**
When skills reference tools you don't have, substitute OpenCode equivalents:
- \`TodoWrite\` → \`todowrite\`
- \`Skill\` tool → OpenCode's native \`skill\` tool
- \`Read\`, \`Write\`, \`Edit\`, \`Bash\` → Your native tools

Use OpenCode's native \`skill\` tool to list and load skills.

**Document language:** ${langInstruction}`;

    _bootstrapCache = `<EXTREMELY_IMPORTANT>
You have specai.

**IMPORTANT: The bootstrap skill content is included below. It is ALREADY LOADED - you are currently following it. Do NOT use the skill tool to load "specai-bootstrap" again - that would be redundant.**

# Workflow bootstrap
${content}

${toolMapping}
</EXTREMELY_IMPORTANT>`;

    return _bootstrapCache;
  };

  return {
    config: async (config) => {
      // Register ONLY specai slash commands from .opencode/commands.json
      // Skills are NOT registered via config.skills.paths — this prevents
      // OpenCode from auto-generating a slash command for every skill.
      // Instead, skills are loaded by our custom `skill` tool below.
      config.command = config.command || {};
      const commandsPath = path.resolve(__dirname, '../commands.json');
      if (fs.existsSync(commandsPath)) {
        try {
          const commands = JSON.parse(fs.readFileSync(commandsPath, 'utf8'));
          for (const key of Object.keys(config.command)) {
            if (key.startsWith('specai-') || key.startsWith('spec-')) {
              delete config.command[key];
            }
          }
          for (const [name, def] of Object.entries(commands)) {
            config.command[name] = def;
          }
        } catch (e) {
          console.error('specai: failed to load commands.json', e.message);
        }
      }
    },

    'experimental.chat.messages.transform': async (_input, output) => {
      const bootstrap = getBootstrapContent();
      if (!bootstrap || !output.messages.length) return;
      const firstUser = output.messages.find(m => m.info.role === 'user');
      if (!firstUser || !firstUser.parts.length) return;

      if (firstUser.parts.some(p => p.type === 'text' && p.text.includes('EXTREMELY_IMPORTANT'))) return;

      const ref = firstUser.parts[0];
      firstUser.parts.unshift({ ...ref, type: 'text', text: bootstrap });
    },

    tool: {
      // Override the built-in `skill` tool so specai skills are loaded
      // from our directory without being registered in OpenCode's skill
      // system (which would auto-generate slash commands for them).
      skill: {
        description: skillToolDescription,
        parameters: {
          type: 'object',
          properties: {
            name: {
              type: 'string',
              description: 'The name of the skill to load',
            },
          },
          required: ['name'],
        },
        execute: async (params) => {
          const notFound = (requestedName) => {
            const names = specaiSkills.map(s => s.name).join(', ');
            return `Skill "${requestedName}" not found. Available specai skills: ${names}`;
          };

          const name = params && typeof params === 'object' ? params.name : undefined;
          if (typeof name !== 'string' || name.length === 0 || !specaiSkillPaths.has(name)) {
            return notFound(typeof name === 'string' ? name : String(name ?? ''));
          }

          const realSkillPath = resolveContainedSkillPath(specaiSkillPaths.get(name));
          if (!realSkillPath) {
            return notFound(name);
          }

          const fullContent = fs.readFileSync(realSkillPath, 'utf8');
          const { content } = extractAndStripFrontmatter(fullContent);
          return content;
        },
      },
    },

  };
};
