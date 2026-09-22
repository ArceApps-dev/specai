---
name: specai-dispatching-parallel-agents
description: Use when at least two independent tasks may run concurrently.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Dispatching parallel agents

Parallelize only tasks explicitly marked Parallelizable: Yes whose dependencies are complete and whose workspaces, files, and shared resources are disjoint. Run at most three tasks at once. Otherwise, execute sequentially.

Give each worker the exact task, relevant decisions, allowed files, and expected result. A polling timeout is not completion; continue waiting for the same worker rather than duplicating its task.

When tasks finish, integrate their results and resolve any conflict before the single global verification gate. Do not parallelize work with shared state or bundle unrelated changes.
