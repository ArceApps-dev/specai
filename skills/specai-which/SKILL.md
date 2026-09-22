---
name: specai-which
description: Given a prompt, route to the matching SpecAI flow without invoking it.
command: "/specai-which"
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# SpecAI router

Read-only: recommend a slash command with a one-line reason; never invoke it or modify files. If intent or flow is genuinely ambiguous, ask one clarifying question rather than guessing.

Route by intent:

- New, small, isolated implementation or fix → /specai-mini.
- New feature or change without an approved design → /specai-plan. With approved design and an implementation choice, continue the execution flow.
- Explore or understand existing behavior → /specai-explore.
- Check acceptance evidence → /specai-verify.
- Review current changes for over-engineering → /specai-review.
- Report a problem with an active plan → /specai-iterate.
- Audit bloat → /specai-audit; explore architecture or trade-offs → /specai-explore.
- View/select pending plans → /specai-backlog.
- Initialize/setup → /specai-onboarding; general settings → /specai-config; create proposal docs after PRD approval → /specai-write-propose; inspect progress → /specai-status.
- If none clearly fits → /specai-help.

Recommend only the command and concise rationale, with the user's prompt as an optional argument where useful. The user decides whether to run it.
