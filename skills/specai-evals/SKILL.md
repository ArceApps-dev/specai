---
name: specai-evals
description: Verifies that every SKILL.md complies with its structural contract (valid frontmatter, gate sections, declared dependencies, and canonical acceptance source). Run via scripts/specai-evals.sh.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.1"
---

# specai-evals

The structural contract checker for `skills/*/SKILL.md`, implemented by `scripts/specai-evals.sh`.

## What it checks

For each `skills/<name>/SKILL.md`:

1. **Frontmatter is valid YAML** starting with `---` and containing `name` and `description`.
2. **The `name` field matches the directory name**.
3. **The `description` is non-empty** (single line or valid block scalar) and the body has at least 10 lines.
4. **Gate presence** for key workflow skills (`specai-bootstrap`, `specai-grill-me`, `specai-writing-plans`, `specai-verification-before-completion`, `specai-finishing-a-development-branch`, `specai-iteration`).
5. **Cross-skill dependencies** declared under `## Required Skills`, `## Required Sub-Skills`, or `## Dependencies` point to existing `skills/<ref>/` directories.
6. **Canonical acceptance source:** `skills/specai-verification-before-completion/SKILL.md` references `verify.md` and contains no legacy `_plan.md` checklist.

## How to run

```bash
bash scripts/specai-evals.sh           # full eval
bash scripts/specai-evals.sh --strict  # fail on warn
bash scripts/specai-evals.sh --json    # machine-readable
```

## Boundaries

- Read-only: inspects `skills/*/SKILL.md` and reports per-skill and aggregate status without modifying files or auto-fixing violations.

## When to run

- Before any release or PR (also executed in CI via `tests/run-all.sh`).
- After adding, removing, or editing any skill or its frontmatter.

## Recovery on failures

1. Fix YAML syntax or missing `name`/`description` fields.
2. Align `name` with the skill directory name.
3. Restore missing required gate markers or update broken skill references in dependency sections.
4. Ensure `specai-verification-before-completion` keeps `verify.md` as the single acceptance source.
