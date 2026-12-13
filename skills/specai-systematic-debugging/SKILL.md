---
name: specai-systematic-debugging
description: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Systematic Debugging

**Core principle:** ALWAYS find the root cause before attempting fixes. Symptom fixes waste time and introduce new bugs.

## The Iron Law (INQUEBRANTABLE)

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

Applies to all bugs, test failures, build errors, and unexpected behavior, especially under time pressure or when a quick patch looks obvious. Do not propose fixes before completing Phase 1.

## The Four Phases

Complete each phase before moving to the next:

### Phase 1: Root Cause Investigation
1. **Read errors completely:** inspect full messages, stack traces, file paths, and line numbers.
2. **Reproduce consistently:** confirm exact trigger steps; if not reproducible, gather data rather than guessing.
3. **Check recent changes:** inspect `git diff`, recent commits, config, dependencies, and environment differences.
4. **Instrument multi-component boundaries:** log inputs, outputs, and state at each boundary to isolate which layer fails.
5. **Trace data flow backward:** when a failure occurs deep in a call stack, trace invalid values up the callers until you find the original trigger; fix at the source, not at the symptom.

### Phase 2: Pattern Analysis
1. Locate working examples of similar code in the repository and read reference implementations completely.
2. List every difference between working and broken paths, including dependencies, config, and assumptions.

### Phase 3: Hypothesis and Testing
1. State one specific hypothesis: *"I think X is the root cause because Y."*
2. Test minimally—change one variable at a time.
3. If the test disproves the hypothesis, revert and form a new one; do not stack speculative fixes. If you do not understand something, say so and investigate further.

### Phase 4: Implementation
1. **Write a failing reproduction test** before fixing (use `specai-test-driven-development`).
2. **Implement a single focused fix** targeting the root cause—no bundled refactoring.
3. **Verify the fix** with fresh test evidence (use `specai-verification-before-completion`).
4. **3-attempt architecture gate:** if a fix fails, count attempts:
   - `< 3` failed fixes: return to Phase 1 with the new evidence.
   - `>= 3` failed fixes: **STOP.** Repeated failures or fixes that create new symptoms elsewhere signal an architectural problem, not a missed typo. Question the underlying design and discuss with the user before attempting Fix #4.

## Supporting Techniques

- **Defense-in-depth:** after fixing the root cause at its source, add validation at key boundaries (entry point, business logic, environment guards) so the bug becomes structurally impossible.
- **Condition-based waiting:** in async or flaky tests, poll for the actual condition with a bounded timeout instead of arbitrary `sleep`/`setTimeout` delays (unless testing timing behavior itself, in which case document why).
- **Environmental/external causes:** only conclude "no internal root cause" after completing Phases 1–3; document findings and add explicit handling (retry, timeout, clear error, logging).

## Red Flags — STOP and Return to Phase 1

- "Quick fix for now, investigate later" or "just try changing X and see"
- Bundling multiple unverified changes at once
- Skipping the reproduction test or proposing fixes before tracing data flow
- Attempting a 4th fix after 3 failures without questioning the architecture
