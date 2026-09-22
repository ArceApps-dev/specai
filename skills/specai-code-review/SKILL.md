---
name: specai-code-review
description: Review the completed implementation as part of the single global verification gate.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Global review

Run this review once, after all implementation tasks and as part of the global
build/verification gate. Check the complete change against the feature and
project specs, approved design, scope, security, regressions, and whether tests
prove real behavior. The review is read-only; the verification skill owns the
SPEC_DRIFT command and acceptance checks.

Then run the verifier against `verify.md`. These are stages of one technical
gate, not separate approvals. If either finds a real gap, add a corrective task,
implement it, run its focused check, and rerun the global gate after the batch.
The manual HTD and Gate UA live only in `verify.md` and occur after the gate
passes.
