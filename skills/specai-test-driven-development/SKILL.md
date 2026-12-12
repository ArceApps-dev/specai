---
name: specai-test-driven-development
description: Use for code changes that alter behavior, before implementation.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Test-driven development

Use TDD when code behavior changes. A test must prove a real, observable result
at the boundary actually changed.

## Red-green

1. Select the smallest useful test for the requested behavior or a real
   regression. Assert an observable outcome on the changed critical path.
2. Run it first. Confirm it fails for the missing behavior, not setup or test
   defects.
3. Implement the smallest change.
4. Re-run the focused test and confirm it passes. Add cases only for distinct,
   required behavior.

## Choose the real seam

Use a unit test for isolated logic. When changing DI, composition, or wiring,
write a focused real integration test through the affected composition. For a
visible flow, follow the real entry point to an observable outcome. For
example, when a record button starts nothing, exercise the rendered button
through the recording-start behavior; a ViewModel-only test with mocked calls
cannot prove the wiring. Use mocks/fakes only at external boundaries such as
the operating-system API; never replace the app's critical path.

Triangulation is optional. Add a second case only for distinct meaningful
behavior or an edge case; there is no mandatory case count or coverage target.

Do not assert implementation details, source text, calls to mocks without a
behavior contract, silent no-ops, or results produced by a simulation that
bypasses the real path.

For documentation, configuration, and other non-behavioral changes, use the
relevant validator or direct check; do not invent behavior tests. During
implementation, run **only** the task's focused test or direct check per commit;
run the full build and complete suite (`run-all.sh`, `specai-evals.sh`, etc.)
**once** at the single global gate, never on intermediate commits.

## Evidence

Report the command and observable result for the focused check. At the global
gate, classify evidence as appropriate to the change: `STATIC`, `TEST`,
`INTEGRATION`, `RUNTIME`, or `RUNTIME_UNVERIFIED`. Do not claim completion
when required runtime evidence remains unverified.
