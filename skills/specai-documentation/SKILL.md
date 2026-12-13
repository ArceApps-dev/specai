---
name: specai-documentation
description: Use when creating or updating concise feature or project documentation.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Documentation

Update only the documents required by the task. Follow
`specai-living-documents` for the six files and their ownership; keep each fact
in its owner document.

During implementation, update the relevant task before its scoped commit.
Update the plan only for a material decision, blocker, correction, or outcome.
Keep evidence concise and current; do not duplicate the task definition or the
manual acceptance checklist. Use direct validation for documentation-only
changes.

Write documentation directly by default. If the platform offers native workers,
a bounded documentation update may be delegated when its files are independent.
Supply only task-specific instructions; never require a named documentation
agent, model, provider, profile, or persistent role.

## Pause on doubts

While creating or updating any documentation, stop immediately whenever a doubt,
multiple undefined options, or a new undiscussed topic arises. Do not continue
drafting or make implicit decisions when a needed definition is missing.

Present the open point concisely in the active conversation language, ask for
confirmation, and resume drafting only after receiving the user's answer:

```markdown
**Documentation paused — clarification needed**
- **Context:** <document or section being drafted>
- **Doubt / open decision:** <specific doubt, undefined options, or new undiscussed topic>
- **Options (if applicable):** <concise alternatives and trade-offs>
- **Question:** <single direct confirmation needed before resuming>
```
