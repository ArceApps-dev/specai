---
name: specai-subagent-driven-development
description: Use when independent implementation tasks can benefit from native parallel workers.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Parallel implementation

Use the platform's generic native workers only for independent tasks. Do not
install or configure SpecAI agent roles. Keep each handoff limited to the task,
its acceptance criteria, allowed files, dependencies, and relevant decisions.

Run at most 3 ready tasks in parallel, and only when their workspaces and
write sets do not conflict. If independence is unclear, work sequentially.

For each task, follow `specai-test-driven-development`, update its living
documents before committing, and commit only that task and its documentation.
Documentation for a completed task may overlap the next task's implementation;
serialize shared-document updates and commits. Run the broad suite and global
review once after all tasks, not after every task.
