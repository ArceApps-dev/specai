---
name: specai-help
description: Use when the user asks how to start or which SpecAI command to use.
command: "/specai-help"
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# SpecAI help

Give a short explanation, not a fixed long script.

- Start a feature with `/specai-plan`.
- Use `/specai-mini` for a small, isolated change.
- Use `/specai-explore` to discuss or inspect without starting a feature.
- `/specai-write-propose` creates the five proposal documents after PRD
  approval; the user approves the proposal once and chooses implement/backlog.
- `/specai-verify`, `/specai-iterate`, and `/specai-finish` handle verification,
  corrective work, and accepted-feature delivery.
- `/specai-backlog`, `/specai-status`, `/specai-init`, and `/specai-config`
  manage saved proposals, progress, initialization, and general settings.

Each feature has six concise living documents: `prd`, `spec`, `designs`,
`plan`, `tasks`, and `verify`. Project-wide functional documentation lives in
`docs/specai/project/`. SpecAI uses native generic workers when useful; it has
no preconfigured agent roles or per-role models.
