---
name: specai-requesting-code-review
description: Use when the user explicitly requests a standalone code review outside the SpecAI global gate.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Standalone code review

The SpecAI flow already performs one global review after all implementation
tasks. Do not invoke this skill per task or as an extra finish gate.

When the user explicitly requests a separate review, inspect the requested diff
against its requirements and report only actionable findings with file and line
evidence. Make no code changes unless asked.
