---
name: specai-which
description: Given a prompt, route to the matching SpecAI flow without invoking it.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# SpecAI router

Read-only: recommend a slash command (or skill when no slash command exists) with a one-line reason; never invoke it or modify files. If intent or flow is genuinely ambiguous, ask one clarifying question rather than guessing.

Route by intent:

- New, small, isolated implementation or fix → `/specai-mini`.
- New feature or change without an approved design → `/specai-plan`. With approved design and an implementation choice, continue the execution flow.
- Create proposal docs after PRD approval → `/specai-write-propose`.
- Explore or understand existing behavior, architecture, or trade-offs → `/specai-explore`.
- Check acceptance evidence → `/specai-verify`.
- Report a problem with an active plan → `/specai-iterate`.
- Close an accepted feature and open a PR → `/specai-finish`.
- Review current changes for over-engineering → `/specai-review`; audit repository bloat → `/specai-audit`.
- View/select pending plans → `/specai-backlog`.
- Initialize `docs/specai/project/` → `/specai-init`; new-user walkthrough → `specai-onboarding` skill; inspect current progress → `specai-status` skill.
- If none clearly fits → `specai-help` skill.

Recommend only the command and concise rationale, with the user's prompt as an optional argument where useful. The user decides whether to run it.
