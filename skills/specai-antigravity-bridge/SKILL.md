---
name: specai-antigravity-bridge
description: Use when Antigravity's plan mode would create a second plan alongside an active SpecAI feature.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Antigravity plan bridge

If the repository has an active SpecAI feature with `plan.md` and `tasks.md`,
read them and continue that plan instead of creating a competing one. If no
SpecAI feature is active, Antigravity's normal plan mode is available unless
the user explicitly starts `/specai-plan`.

When independent tasks benefit from delegation, use Antigravity's native
generic subagents with the task scope, acceptance criteria, and allowed files.
Do not install SpecAI role agents or add a separate dispatch framework.

Keep this bridge about Antigravity behavior. The active feature documents and
`docs/specai/project/` remain the sources for feature and project decisions.
