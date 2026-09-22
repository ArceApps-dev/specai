---
name: specai-iteration
description: Use when the user reports an issue or requests a change after implementation or acceptance.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Iteration

1. Clarify the reported problem and expected result from user input and codebase facts. Ask only about unresolved decisions; use grill-me if the change needs design work.
2. Add scoped corrective tasks to `tasks.md`, preserve the original criteria in `verify.md`, and record the change in `plan.md` before implementation.
3. Implement each corrective task with TDD for behavior changes, or direct checks for documentation/configuration changes. Update the living docs and make one scoped commit per completed task. Do not add a per-task review or approval gate.
4. After the corrective batch, run the single global build/review/verifier gate. If it fails, preserve the failed criterion, add a corrective task, run its focused check, and repeat the global gate after that batch.
5. After global PASS, present the manual HTD from `verify.md` and request explicit user acceptance before `/specai-finish`.

Do not restart the feature from scratch or change its contract silently. If the requested result conflicts with the approved spec or existing work, state the exact conflict and ask which outcome to use.
