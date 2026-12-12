---
description: "Verify implementation against acceptance criteria."
---
Run the single final global gate (once after all task commits, never per intermediate commit) against acceptance criteria:

1. Find the feature's `-spec.md`, `-plan.md`, and `-verify.md` files.
2. Run the full build and complete test suite (`run-all.sh`, `specai-evals.sh`, etc.) once.
3. Check each acceptance criterion against current HEAD and report pass/fail with evidence.
4. On failures, add corrective tasks.