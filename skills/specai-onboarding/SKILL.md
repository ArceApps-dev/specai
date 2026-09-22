---
name: specai-onboarding
description: Use when a new user wants to check or initialize a SpecAI installation.
command: "/specai-onboarding"
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Onboarding

Run `bash scripts/specai-doctor.sh --json` and report missing configuration,
skills, or project documentation. Offer `bash scripts/specai-init.sh` if
initialization is needed; do not change the user's configuration without
asking.

For feature grounding, inspect only code relevant to the affected unit; do not
inventory the whole repository.

Explain the shortest path:

1. Start a feature with `/specai-plan`.
2. Approve the brief PRD.
3. Review and approve one combined proposal, then choose implementation or
   backlog.
4. Implement tasks with TDD, update their living documents, and commit each
   task.
5. Complete the global verification gate, manually accept the result, then use
   `/specai-finish` to push the branch and create a PR.

SpecAI has no persistent agent roles or per-role model setup. The platform's
native generic workers are optional for independent parallel tasks.
