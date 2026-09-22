---
name: specai-using-git-worktrees
description: Use when starting an approved implementation and its feature worktree must be created or reused
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Using Git Worktrees

## Policy

- Keep exploration, PRD approval, and the six feature documents on the current checkout.
- Start implementation only after proposal approval and the user's `implement` choice.
- Put each implementation branch in its own linked worktree. Use `feature/<reponame>_<feature-slug>`.
- Backlog creates neither a branch nor a worktree.
- Reuse the linked worktree for the same feature when it already exists. If already in it, continue there; never nest worktrees or create a duplicate.

## Establish or reuse the worktree

1. Identify the repository, current branch, and linked worktrees with `git rev-parse --show-toplevel`, `git branch --show-current`, and `git worktree list --porcelain`.
2. If the current directory is the worktree for this feature, reuse it. If the feature's worktree exists elsewhere, continue there.
3. Otherwise create the feature branch and linked worktree from the current `HEAD`, using the platform's native worktree support when available; use `git worktree add <path> -b <branch>` only when it is not. Follow the project's declared worktree location.
4. If setup is blocked by permissions, stop and report the blocker. Do not fall back to implementing in the current checkout.
5. Run the project's documented setup and baseline checks. Report any pre-existing failures before implementation.
6. Confirm the worktree path and feature branch before proceeding.
