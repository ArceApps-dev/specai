---
name: specai-assumptions-consolidation
description: "Summarize design agreements and traceable technical assumptions before planning."
command: false
---

# Assumptions consolidation

At the design-to-planning handoff, summarize decisions already agreed in the conversation and list only technical assumptions that remain necessary.

### Summary of Agreed-upon Decisions
Group concise, concrete decisions by relevant area (scope, architecture, UX, data).

### Technical Assumptions
Use a strictly numbered list. Each assumption must be specific, actionable, and traceable to a risk or constraint; do not use bullets or placeholders. Distinguish assumptions from user-approved decisions.

If the user corrects an assumption, update the summary and renumber the affected list. Reflect consequential domain or architecture changes in CONTEXT.md/ADRs through the documentation workflow. Do not add an approval gate or block planning solely to obtain sign-off on the list.
