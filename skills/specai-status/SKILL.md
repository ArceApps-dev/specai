---
name: specai-status
description: Use when the user asks for the current feature, task, verification, or Git status.
command: "/specai-status"
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Status

Read-only. Inspect the current branch and the active feature folder under
`docs/specai/`. Report only what the files and Git state show:

- feature and branch;
- completed and next pending task;
- latest verification result and any open corrective task;
- latest task commit, if relevant.

If there is no active feature or the state is ambiguous, say so. Do not infer
completion from task checkboxes alone; check the current verification evidence
and user-acceptance state. Keep the report brief.
