# Codex tool mapping

| Skill tool | Codex equivalent |
| --- | --- |
| `Task` / delegate independent work | `spawn_agent` when available; otherwise work sequentially |
| Wait for a worker | `wait_agent`; a poll timeout is not task completion |
| Close a completed worker | `close_agent` when available |
| `TodoWrite` | `update_plan`, when useful |
| `Skill` | Load the matching SpecAI skill |
| Read, edit, shell | Use the available workspace tools |

Prefer direct work for one small task. Use platform-native generic workers only for independent tasks
with disjoint files; give each the task, relevant decisions, allowed files, and
acceptance result. Do not install SpecAI-specific agent roles or model settings.

For Git operations that the desktop sandbox cannot perform, use the app's
branch/publish controls instead of retrying outside the sandbox.
