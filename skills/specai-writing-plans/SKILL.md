---
name: specai-writing-plans
description: Turn settled requirements into a concise, executable task plan and acceptance contract.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Writing plans

Use after requirements and design decisions are settled. Do not use a plan to
hide unresolved product or implementation choices.

## Absolute Gates

Before writing tasks, settle scope, requirements, and decisions. Each task must
name its scope, dependencies, `Parallelizable: yes/no`, focused verification,
and a clear completion condition. If a needed decision is missing, return to
clarification; never invent it.

Use `specai-living-documents` as the source of truth for the six files and
their ownership. Keep the PRD brief. After the five proposal documents are
written, present one combined summary so the user can approve the proposal and
choose implement/backlog.

## Task contract

Break implementation into small, coherent units that each earn one scoped
commit; do not use arbitrary minute counts or split work by technical layer.
In the compact task form, every task states:

- exact files and intended change;
- dependencies and `Parallelizable: yes/no`;
- behavior assertion and the smallest useful focused check;
- one exact `Run:` command and observable `Expected:` result.

The listed files define that task's commit scope. Do not repeat the same file
map in plan or designs. Add detailed steps only when a task cannot be executed
unambiguously from these fields. Historical Implementation Contract blocks
remain valid; new tasks need not copy their fields into another block.

Use only three task states: `pending`, `in_progress`, and `completed`. Set
`in_progress` at start. Set `completed` only after focused checks and the
living-document update, before committing the task. Step checkboxes are
instructions, not a second progress tracker.

Use TDD for changed behavior, not for prose, configuration, or mechanical
changes. For those, specify a direct validator or observable check. If a task
changes composition or wiring, name the focused integration check that follows
the real affected path. Do not require the broad suite per task.

Acceptance criteria describe the complete goal, not task completion. Keep the
set small but sufficient; each criterion has a stable ID, observable
Given/When/Then, a verification seam, an exact check, and evidence tied to the
current HEAD. Do not repeat the requirement in an additional Invariant field
or manually copy task coverage into verify; derive coverage from task criteria.
Tasks may cover criteria, but completed task checkboxes alone do not prove the
goal.

## Parallel work

Mark every task explicitly parallelizable or not. Parallelize only ready tasks
with disjoint write sets/workspaces, up to three at a time. The task plan must
identify shared resources and dependencies so the orchestrator need not guess.
Shared document updates and commits remain serialized.
