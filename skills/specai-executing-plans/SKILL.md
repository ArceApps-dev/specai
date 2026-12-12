---
name: specai-executing-plans
description: Use to execute an approved, written implementation plan.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Executing plans

Execute only after the PRD is approved, the user chose implementation, and all
six concise feature documents exist. Critically read the plan and task
instructions. Resolve unclear or blocked work; do not guess.

## Branch and recovery

Keep PRD, document, and backlog work branchless. After the implementation
choice, create/use the feature branch from current HEAD; never implement on a
protected branch. Backlog choice exits without a branch or Git operation.

At session start, recover task status from `tasks.md` and material decisions or
blockers from `plan.md`. Unknown IDs, divergent state, or unmet dependencies
block execution.

## Task cycle

For behavior changes, follow TDD: add a focused test proving the requested
behavior, implement it, and run **only** that task's focused test/check before
committing. Do not add artificial tests for documentation, formatting, or
mechanical edits (use a direct check). Never run the full test suite
(`run-all.sh`, `specai-evals.sh`, etc.) on intermediate task commits.

Keep each task `in_progress` through its focused check. Update task status and
any material plan event, then make the scoped task commit including its
documentation. If commit fails, leave the task incomplete.

## Native workers are optional

Work directly by default. During implementation, documentation, research, or
command execution, the current platform may use its own native worker mechanism
for a bounded independent piece of work. This is an execution convenience, not
part of the SpecAI data model.

Do not define persistent roles, agent names, model/provider defaults, profiles,
routing tables, worker rosters, lifecycle scripts, or `Parallelizable`
metadata. Do not select any named model/provider on SpecAI's behalf. Give any native worker only the task-specific scope and
expected evidence. If files or state overlap, execute sequentially.

## One global completion gate

After all tasks and corrective tasks are complete, run the full build and
complete suite (`run-all.sh`, `specai-evals.sh`, etc.) **once**, one review of
the complete change against the feature and project specs, approved design,
scope, security, regressions, and test quality, then the verifier against
verify.md. A failed, partial, or unverified criterion becomes concrete
corrective work; do not claim completion.

After verifier PASS, follow verify.md to present and record the manual HTD and
request explicit Gate UA. Wait for the user's tested, explicit acceptance; only
then enter `specai-finishing-a-development-branch`.
