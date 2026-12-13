---
name: specai-code-review
description: Review the completed implementation at the single global verification gate, or perform a standalone review when explicitly requested by the user.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.1"
---

# Code review

## Global gate review

Run this review once, after all implementation tasks and as part of the global
build/verification gate. Do not invoke it per task or as an extra finish gate.

Check the complete change against the feature and project specs, approved
design, scope, security, regressions, and whether tests prove real behavior. The
review is read-only; the verification skill owns the `SPEC_DRIFT` command and
acceptance checks.

Then run the verifier against `verify.md`. These are stages of one technical
gate, not separate approvals. If either finds a real gap, add a corrective task,
implement it, run its focused check, and rerun the global gate after the batch.
The manual HTD and Gate UA live only in `verify.md` and occur after the gate
passes.

## Standalone review (on explicit request)

When the user explicitly requests a separate code review outside the global
gate, inspect the requested diff against its requirements and report only
actionable findings with file and line evidence. Make no code changes unless
asked.
