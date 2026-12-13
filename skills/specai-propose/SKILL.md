---
name: specai-propose
command: false
description: Use when `/specai-write-propose` is invoked after approval of a feature PRD.
---

# Propose Feature Artifacts

`/specai-write-propose` is the user-facing command for skill `specai-propose`.

From an approved `*-prd.md`, create five same-prefix siblings in its feature directory: `*-spec.md`, `*-designs.md`, `*-plan.md`, `*-tasks.md`, and `*-verify.md`.

Keep them concise and non-duplicative using `specai-living-documents` ownership.
Prefer compact task and verification forms; omit duplicate task lists, coverage
matrices, boilerplate formulas, and routine command logs. Use only the approved
PRD, settled interview, and repository facts; if a doubt, undefined option, new
undiscussed topic, or unresolved decision arises, stop drafting immediately
without making implicit decisions, ask for confirmation using
`specai-documentation`'s clarification format (returning to grill-me if needed),
and resume only after the user answers.

Run only mechanical pre-gate checks: all five files exist, requirements map to
tasks and acceptance criteria, and no contradictions or undefined paths/commands
remain. Use existing validators where available.

Present one concise summary for a single decision: approve the proposal and
choose implement or backlog. No per-file approval, branch creation, or code
execution here.
