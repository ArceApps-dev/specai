---
name: specai-plan
description: Orchestrate the normal SpecAI flow from a defined request through implementation and acceptance.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# specai-plan

The `/specai-plan` command is the only normal entry point and a light
orchestrator. Skills are loaded progressively only when their responsibility
applies; no separate workflow engine is needed. Keep the six concise living
artifacts throughout Full and Mini.

## Flow

1. Ground the request in the repository, inspecting only code relevant to the
   semantically affected unit. If its project spec is missing, report this and
   offer to create one in the proposal. If the request/task is undefined, use
   brainstorming first; otherwise skip brainstorming.
2. Use grill-me to resolve scope, behavior, technology, edge cases, and
   verification. Re-ask when an answer is unclear; research and present
   options when asked. Do not invent decisions or leave implementation
   questions open.
3. Write a brief PRD and get the user's approval.
4. Invoke `/specai-write-propose` (loads `specai-propose`) to create the other
   five feature documents: spec, designs, plan, tasks, and verify. Run mechanical document checks,
   then present one summary for approval and the implement/backlog choice. Do
   not request approval per document.
5. For implement, create the feature branch now, after the choice. For backlog,
   create no branch.
6. Execute tasks through `specai-subagent-driven-development`.
7. Run the single global gate through
   `specai-verification-before-completion`. On failure, preserve criteria and
   use the corrective loop below.
8. After global PASS, present the manual HTD from verify and wait for explicit
   user acceptance. Only then may the user invoke `/specai-finish`.

Mini uses the same six documents and acceptance contract as Full; it shortens
content and discussion, not evidence or necessary safety requirements.

## Task execution

Each task declares `Depends On` and `Parallelizable: yes/no`. Maximum
concurrency is 3 tasks, and only independent, ready tasks with disjoint
workspaces and write sets may run together. Documentation for completed task N
may overlap planning or implementation of eligible N+1. Each handoff names its
task and scope: implementation covers code/tests; documentation covers feature docs.
Serialize shared-document updates and commits.

For each task, use meaningful focused TDD only for behavior changes. The
task status update marks a task complete before its scoped commit, so one
task commit contains that task's implementation and documentation and excludes
other tasks' changes. Broad review/build/suite checks belong to the global
gate, not every task.

## Corrective loop

Preserve the original failed criterion and evidence unchanged. Add a traceable
corrective task and rerun its exact focused re-test. Run the global gate once
after original tasks and once per closed corrective batch, not after each
correction. Repeat batches until every criterion passes against current HEAD.

## Recovery

Resume from the six feature documents: task status in tasks, concise execution
state in plan, and criterion/evidence state in verify. Do not recreate
completed decisions or infer missing state. Ask only for a genuine unresolved
decision.
