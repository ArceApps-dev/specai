---
name: specai-onboarding
description: Use when a new user wants the shortest path to start using SpecAI in a project.
command: "/specai-onboarding"
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Onboarding

SpecAI requires no project-specific configuration, persistent agent roles, model
profiles, personality presets, or framework-specific setup.

Inspect only the repository area relevant to the user's intended change. If
`docs/specai/project/` does not exist, create it when project-level functional
documentation is first needed; do not inventory the whole repository just to
initialize SpecAI.

Explain the shortest path:

1. Start a feature with `/specai-plan`.
2. Clarify the request and approve the brief PRD.
3. Review the combined proposal and choose implementation or backlog.
4. Implement tasks with useful TDD while keeping the six living documents current.
5. Run the global verification gate and manual acceptance.
6. Use `/specai-finish` to archive the feature documents, push the branch, and open a PR.

The platform's native generic workers are optional for genuinely independent
parallel tasks. SpecAI itself only defines the SDD workflow and documentation
contract.
