---
name: specai-living-documents
description: Keep the six feature documents concise and current during implementation.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Living documents

Full and Mini use the same six documents. Give each fact one owner:

- `prd.md`: problem, desired outcome, scope and exclusions. Do not copy design.
- `spec.md`: behavior, invariants and the delta to project specs.
- `designs.md`: chosen approach and why; record only material alternatives.
- `plan.md`: execution order and material decisions, blockers or changes of
  direction. Do not copy the task list or keep a command diary.
- `tasks.md`: the only task list. Each task names exact files, intended change,
  dependencies, criterion IDs, one focused command and expected result, and
  status. Do not store agent, worker, provider, model, or parallelization metadata.
- `verify.md`: global Given/When/Then criteria, type, seam, exact check,
  current-HEAD evidence, failures/correctives and manual HTD.

After a task's focused test or direct check passes, update `tasks` to mark its
state `completed` and commit that task's code and documentation together. Use
the three states defined by `specai-writing-plans`. Always serialize
shared-document writes and commits. Record a plan entry only for a decision,
blocker, corrective batch, or outcome needed to resume or understand the work.

Do not run code review or the full suite per task commit. Update `verify` at
the single global gate, where the full suite runs once. A failure preserves its
criterion and evidence and adds a traceable corrective task. Keep notes factual
and brief.
