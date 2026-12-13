---
name: specai-write-prd
description: "Turn resolved design agreements into a concise product requirements document."
command: false
---

# Write the PRD

Use grounded grill-me decisions and relevant domain records to write a short, concrete PRD at `docs/specai/YYYYMMDD-<topic>/YYYYMMDD-<topic>-prd.md`. Keep it focused on requirements, not design or plan details. Use the active conversation language with no placeholders.

Cover these points briefly:

1. **Problem and solution** — user pain and intended outcome.
2. **User stories** — core user goals only.
3. **Constraints** — approved boundaries and project constraints; leave design to designs.
4. **Edge cases** — only those that change the expected outcome.
5. **Out of scope** — exclusions that prevent real ambiguity.

Present the PRD path and a brief summary. Follow `/specai-plan` approval and document-creation order; add no separate per-skill approval gate. Keep PRD drafting branchless.

If any doubt, undefined option, or new undiscussed topic arises while drafting the PRD, pause immediately without making implicit decisions, ask for confirmation using `specai-documentation`'s clarification format, and resume only after the user answers.
