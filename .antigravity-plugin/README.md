# SpecAI for Antigravity

Install the plugin from this repository with `./specai install`, then restart
Antigravity. The plugin exposes the canonical `skills/` collection. Keep the
projection synchronized with:

```bash
./scripts/sync-antigravity-plugin.sh --check
```

SpecAI does not ship agent roles, model/provider profiles, routing rules, or worker lifecycle machinery. Work runs directly by default; Antigravity's native worker capability may be used as an execution detail for bounded independent work, with only task-specific instructions.

Start with `/specai-plan` for the normal feature flow. Use other `/specai-*`
commands as focused shortcuts or recovery points. The six feature documents
and project-wide specifications live in `docs/specai/`.
