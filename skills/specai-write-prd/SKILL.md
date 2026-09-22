---
name: specai-write-prd
description: "Turn resolved design agreements into a concise product requirements document."
command: false
---

# Write the PRD

Use the grounded grill-me decisions and relevant domain records to write a short, concrete PRD at `docs/specai/YYYYMMDD-<topic>/YYYYMMDD-<topic>-prd.md`. Keep it a source of requirements, not a duplicate design or implementation plan. Use the active conversation language and leave no placeholders.

Cover these points briefly, grouping them when that reads better:

1. **Problem and solution** — user pain and intended outcome.
2. **User stories** — only the core user goals.
3. **Constraints** — approved boundaries and project constraints; leave solution details to designs.
4. **Edge cases** — only those that change the expected outcome.
5. **Out of scope** — exclusions that prevent real ambiguity.

Present the PRD path and a brief summary. Follow the approval and document-creation sequence owned by `/specai-plan`; do not add a separate per-skill review or approval gate. After approval, the workflow creates the other five concise living documents before the implement/backlog choice. Keep PRD drafting branchless.
