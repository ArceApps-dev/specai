---
name: specai-executing-plans
description: Use to execute an approved, written implementation plan.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Executing plans

Execute only after the PRD is approved, the user chose implementation, and all six concise feature documents exist: prd.md, spec.md, designs.md, plan.md, tasks.md, and verify.md. Critically read the plan and task instructions. Resolve unclear or blocked work with the controller; do not guess.

## Branch and recovery

Keep PRD, document, and backlog work branchless. After the implementation choice, create/use feature/<reponame>_<feature-slug> from current HEAD; never implement on a protected branch. Backlog choice exits without a branch or Git operation.

At session start, recover task status from `tasks.md` and material decisions or
blockers from `plan.md`. Historical TASK_STARTED entries may help but are not
required for new features. Unknown IDs, divergent state, or unmet dependencies
block execution.

## Task cycle

For behavior changes, use TDD: first add a focused test that demonstrates the requested behavior, then implement and verify it. Do not create artificial tests for documentation, formatting, or mechanical edits.

Keep each task in progress through its focused checks. After those checks, have
specai-documentation update task status and any material plan event; then make
the scoped task commit including its documentation, following configured
commitMode. If commit fails, leave the task incomplete. Documentation for task
N may overlap an eligible implementation of N+1 only when files and shared
resources are disjoint; serialize commits and documentation handoffs so each
commit contains the matching docs.

## Scheduling

Use dependencies to determine readiness. Parallelize at most three tasks, and only when each task explicitly says Parallelizable: Yes, its dependencies are complete, workspaces/files/shared resources are disjoint, and no task requires solo execution. Missing or conflicting scheduling metadata means sequential work. For Codex-specific delegation, consult `specai-bootstrap/references/codex-tools.md`.

Each handoff carries exact task ID, workspace, shared resources, wave, dependencies, file scope, and expected evidence.

## One global completion gate

After all tasks and corrective tasks are complete, run the full build/test, one review of the complete change against the feature and project specs, approved design, scope, security, regressions, and test quality, then the verifier against verify.md. This is the single global build/review/verification gate; do not add a separate spec-compliance review. A failed, partial, or unverified criterion becomes concrete corrective work; do not claim completion.

After verifier PASS, follow verify.md to present and record the manual HTD and request explicit Gate UA. The HTD is authored only in verify.md. Wait for the user's tested, explicit acceptance; only then enter specai-finishing-a-development-branch, and only for the package the user authorized.
