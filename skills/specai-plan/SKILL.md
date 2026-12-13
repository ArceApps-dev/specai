---
name: specai-plan
description: Orchestrate the normal SpecAI flow from a defined request through implementation and acceptance.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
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
   verification. Re-ask when an answer is unclear; research and present options
   when asked. Do not invent decisions or leave implementation questions open.
3. Write a brief PRD and get the user's approval.
4. Invoke `/specai-write-propose` (loads `specai-propose`) to create spec,
   designs, plan, tasks, and verify. Run mechanical document checks, then
   present one summary for approval and the implement/backlog choice. Do not
   request approval per document. Throughout documentation creation (PRD or
   proposal), pause immediately if any doubt, undefined option, or new
   undiscussed topic arises; never make implicit decisions—ask for confirmation
   and resume only after the user answers.
5. For implement, create the feature branch now, after the choice. For backlog,
   create no branch.
6. Execute the approved tasks. Work directly by default. If the current coding
   platform offers native workers and a bounded piece of implementation,
   documentation, research, or command execution is genuinely independent, the
   controller may delegate that piece with task-specific instructions. SpecAI
   never chooses a worker name, model, provider, role, profile, or agent lifecycle.
7. Run the single global gate through
   `specai-verification-before-completion` (full build, full suite such as
   `run-all.sh` and `specai-evals.sh`, review, and `verify.md` checks). On
   failure, preserve criteria and use the corrective loop below.
8. After global PASS, present the manual HTD from verify and wait for explicit
   user acceptance. Only then may the user invoke `/specai-finish`.

Mini uses the same six documents and acceptance contract as Full; it shortens
content and discussion, not evidence or necessary safety requirements.

## Task execution

Tasks declare their scope, dependencies, intended files, focused verification,
and completion condition. Dependencies determine readiness; SpecAI does not
precompute an agent topology or require `Parallelizable` metadata.

For each task, follow TDD for behavior changes and run **only** that task's
focused test or direct check per commit. Update the living documents before the
scoped task commit, keeping shared-document writes and commits serialized. Never
run the full test suite (`run-all.sh`, `specai-evals.sh`, etc.) or broad review
on intermediate task commits; run them **once** at the single global gate.

When native workers are used, give them only the bounded work, relevant
decisions, allowed files, and expected evidence. Never bind work to any named model/provider. If independence is unclear or
shared state is involved, work directly and sequentially.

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
