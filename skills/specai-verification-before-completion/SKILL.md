---
name: specai-verification-before-completion
description: Run the final evidence-based gate before presenting manual acceptance or claiming completion.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Verification before completion

Run one global gate after all original implementation tasks and their scoped
commits are complete. The gate has one verdict and includes:

1. Run `bash scripts/specai-drift.sh check <Feature-ID>`; stop on `SPEC_DRIFT`.
2. Review the final change against the approved spec and task scopes.
3. Build/compile the project.
4. Run the complete relevant test suite (`run-all.sh`, `specai-evals.sh`, etc.) **once**.
5. Verify every acceptance criterion in `verify.md` against the current HEAD,
   recording exact commands and observable results.

Do not run the full suite or broad gate on intermediate task commits. If a task
changes DI/composition or wiring, it alone gets the focused real integration
check; that does not replace the single global gate.

## Corrective batches

On any FAIL, do not relax or rewrite the approved criterion to fit the
implementation. Preserve failure evidence, create a corrective task with the
exact focused re-test, and return to implementation. Once the whole corrective
batch is complete, run the global gate once. If it fails again, retain the
evidence and create the next batch.

## Manual acceptance

Only after the global gate passes may the controller complete the manual HTD
de aceptación in `verify.md`, using verified startup details and observable
scenarios. Present it and wait for explicit user acceptance. Do not invoke
`/specai-finish` before that acceptance.

No completion claim is valid with failed criteria, incomplete tasks, open
corrective work, or evidence from another HEAD. If a required runtime behavior
cannot be exercised, record `RUNTIME_UNVERIFIED`; do not report complete.
