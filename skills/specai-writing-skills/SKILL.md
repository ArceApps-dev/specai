---
name: specai-writing-skills
description: Use when creating, editing, or checking a skill before release.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# Writing Skills

Keep each skill concise, focused on one responsibility, and no more rigid than its risk requires.

## Choose verification

- For a new or changed instruction that could cause a real incorrect action, run one focused scenario without the instruction, make the smallest change, then rerun that scenario. Add a pressure or variation case only when the risk or first result warrants it.
- For reference, wording, metadata, or mechanical edits with no behavioral effect, inspect the focused diff and run the relevant format/frontmatter evaluator. Do not invent behavior tests.
- Do not require pressure suites, per-skill checklists, separate approvals, or a fixed test count by default.
- Change the skill only to close an observed gap. Re-test only if an edit changes the tested instruction.

## Write

Use lowercase hyphenated names and a short third-person description beginning with “Use when...” that names the trigger. Keep each skill on its own responsibility; cross-reference instead of repeating workflow. Add examples or support files only when they materially improve use.

Use the repository skill evaluator for structural checks. Behavior-changing skill instructions need evidence for the changed behavior; documentation-only edits need direct validation, not build or unit tests.
