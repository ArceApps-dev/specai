---
name: specai-propose
command: false
description: Use when `/specai-write-propose` is invoked after approval of a feature PRD.
---

# Propose Feature Artifacts

`/specai-write-propose` is the user-facing command for skill `specai-propose`.

From an approved `*-prd.md`, create five same-prefix siblings in its feature directory: `*-spec.md`, `*-designs.md`, `*-plan.md`, `*-tasks.md`, and `*-verify.md`.

Keep them concise and non-duplicative using `specai-living-documents` ownership.
Prefer the compact task and verification forms; do not add a duplicate task
list, coverage matrix, boilerplate goal formula, or routine command log. Use
only the approved PRD, settled interview, and repository facts; never invent.
If an essential decision is unresolved, stop and return to grill-me.

Do only mechanical pre-gate validation: all five files exist, requirements map to tasks and acceptance criteria, and no contradictions or undefined paths/commands remain. Use an existing validator where available.

Present one concise summary and request one manual decision: approve the proposal and choose implement or backlog. No per-file approval. Leave later gates and branch handling to the orchestrator; add no code/build tests or gates.
