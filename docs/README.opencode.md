# SpecAI for OpenCode

Add the SpecAI plugin to OpenCode's `plugin` list and restart OpenCode:

```json
{
  "plugin": ["specai@git+https://github.com/ArceApps/specai.git"]
}
```

The plugin loads SpecAI skills on demand and registers the commands in
`.opencode/commands.json`. No setup script, persistent agent role, or per-role
model configuration is required. When parallel work helps, use OpenCode's
native generic delegation with a bounded task prompt.

Use the native `skill` tool to list and load skills. The plugin intentionally
does not copy skills into OpenCode's global skill directory, which would make
each skill appear as an extra command.
