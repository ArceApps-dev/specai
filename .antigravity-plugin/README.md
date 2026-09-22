# SpecAI for Antigravity

Install the plugin from this repository with `./specai install`, then restart
Antigravity. The plugin exposes the canonical `skills/` collection. Keep the
projection synchronized with:

```bash
./scripts/sync-antigravity-plugin.sh --check
```

SpecAI does not ship persistent, role-specific agents or model profiles.
Antigravity's native generic subagents may be used for independent parallel
tasks, with task-specific instructions supplied by the active skill.

Start with `/specai-plan` for the normal feature flow. Use other `/specai-*`
commands as focused shortcuts or recovery points. The six feature documents
and project-wide specifications live in `docs/specai/`.
