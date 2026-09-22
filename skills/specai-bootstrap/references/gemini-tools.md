# Gemini tool mapping

| Skill tool | Gemini CLI |
|---|---|
| `Read` | `read_file` |
| `Write` | `write_file` |
| `Edit` | `replace` |
| `Bash` | `run_shell_command` |
| `Grep` | `grep_search` |
| `Glob` | `glob` |
| `TodoWrite` | `write_todos` |
| `Skill` | `activate_skill` |
| `WebSearch` | `google_web_search` |
| `WebFetch` | `web_fetch` |

For parallel work, use Gemini's native generic subagents and give each worker a
bounded task prompt. Dispatch only independent tasks, at most three at once;
keep shared-document updates and commits serialized. SpecAI provides no
role-specific agent prompts or model assignments.
