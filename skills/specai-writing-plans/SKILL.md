---
name: specai-writing-plans
description: Turn settled requirements into a concise, executable task plan and acceptance contract.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Writing plans

Use after requirements and design decisions are settled. Do not use a plan to
hide unresolved product or implementation choices.

## Absolute Gates

Before writing tasks, settle scope, requirements, and decisions. Each task must
name its scope, dependencies, focused verification, and a clear completion
condition. If a doubt, undefined option, new undiscussed topic, or missing
decision arises while drafting, stop immediately without making implicit
decisions, ask for confirmation using `specai-documentation`'s clarification
format, and resume only after the user answers.

Use `specai-living-documents` as the source of truth for the six files and
their ownership. Keep the PRD brief. After the five proposal documents are
written, present one combined summary so the user can approve the proposal and
choose implement/backlog.

## Task contract

Break implementation into small, coherent units that each earn one scoped
commit; do not use arbitrary minute counts or split work by technical layer.
In the compact task form, every task states:

- exact files and intended change;
- dependencies;
- behavior assertion and the smallest useful focused check;
- one exact `Run:` command and observable `Expected:` result.

The listed files define that task's commit scope. Do not repeat the same file
map in plan or designs. Do not add agent/worker/model metadata to tasks.
Whether a native worker is useful is an execution-time decision.

Use only three task states: `pending`, `in_progress`, and `completed`.
Set `in_progress` at start. Set `completed` only after focused checks and the
living-document update, before committing the task. Step checkboxes are
instructions, not a second progress tracker.

Use TDD for changed behavior, not for prose, configuration, or mechanical
changes (use a direct validator or observable check instead). If a task changes
composition or wiring, name its focused integration check. Run **only** the
task's focused check per commit; the full suite (`run-all.sh`, `specai-evals.sh`,
etc.) runs **once** at the final global gate, never on intermediate commits.

Acceptance criteria describe the complete goal, not task completion. Keep the
set small but sufficient; each criterion has a stable ID, observable
Given/When/Then, a verification seam, an exact check, and evidence tied to the
current HEAD. Completed task checkboxes alone do not prove the goal.
