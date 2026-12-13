---
name: specai-receiving-code-review
description: Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Code Review Reception

**Core principle:** Verify before implementing. Ask before assuming. Technical correctness over social comfort.

## Absolute Rule (INQUEBRANTABLE)

Never implement feedback before: (1) understanding it completely, (2) verifying it against the codebase, and (3) evaluating its technical correctness for this stack.

## Response Pattern

1. **Read** the complete feedback without reacting.
2. **Understand:** restate the requirement or stop and ask. If any item in a multi-item list is unclear, ask before implementing the rest—items are often coupled.
3. **Verify** against actual code, tests, and compatibility constraints. If you cannot verify without missing context, say so and ask how to proceed.
4. **Evaluate:** confirm the change is sound, does not break existing behavior, and passes YAGNI (grep for real usage before building "proper" abstractions for unused code).
5. **Respond** with concise technical acknowledgment or reasoned pushback.
6. **Implement** one item at a time (blocking issues → simple fixes → complex changes), testing each fix individually for regressions.

## No Performative Agreement

Never write "You're absolutely right!", "Great point!", "Excellent feedback!", or "Thanks for catching that!"—especially before verifying.

- When feedback is right: state the fix factually (`Fixed: <change>` or `Good catch — fixed <issue> in <location>`) or just apply it.
- When pushing back: cite concrete code, tests, compatibility needs, or YAGNI without defensiveness; involve the user if it conflicts with prior architectural decisions.
- When your pushback was wrong: correct yourself factually (`Checked <X> and you're right—<Y>. Fixing now.`) without long apologies.

## GitHub Inline PR Replies

When replying to inline review comments on GitHub, reply in the comment thread (`gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`), not as a top-level PR comment.
