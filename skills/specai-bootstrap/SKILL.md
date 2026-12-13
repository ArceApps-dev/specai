---
name: specai-bootstrap
description: Use when establishing SpecAI skill discovery, language, and shared workflow contracts.
command: false
metadata:
  author: ArceApps SpecAI
  version: "2.0"
---

# Bootstrap

Establish the active conversation language, read applicable project
instructions, and load only the skill needed for the current phase. User
instructions take precedence over skills; skills take precedence over defaults.
Do not load phase helpers early.

## Shared artifact contract

Full and Mini use six concise living documents: `prd.md`, `spec.md`,
`designs.md`, `plan.md`, `tasks.md`, and `verify.md`. Mini is shorter in
ceremony and content density, not a different execution or acceptance contract.

`/specai-plan` stays lightweight. `/specai-write-propose` invokes
`specai-propose`. The proposal summary is the single proposal decision point.

Before implementation, the six documents must exist and the user must choose
implement or backlog. Keep proposal and backlog work branchless. Create an
implementation branch only after the user chooses implementation.

## Documentation Gates

**INQUEBRANTABLE:** Full and Mini require all six living documents before
implementation. PRD approval precedes the other five documents, and the single
proposal decision precedes the implement/backlog choice. During documentation
creation, pause immediately on any doubt, undefined option, or new undiscussed
topic—never make implicit decisions; ask for confirmation and resume only after
the user answers.

## Skills and platform tools

Invoke the relevant skill before its phase. Use the current platform's normal
tools directly. If the platform offers native workers, they are optional and
may be used only as an execution detail for bounded independent work. SpecAI
does not define worker roles, names, model/provider choices, profiles, rosters,
routing rules, or lifecycle scripts.

Load grill-me for grounded design clarification, write-prd for a concise PRD,
documentation for the six artifacts and their updates, execution skills only
after the user chooses implementation, and verification/finish skills only at
their respective phases.

## Consumer-project boundary

SpecAI is project-agnostic. Never copy consumer-specific product names,
branding, domain rules, deployment/release procedures, content workflows,
framework conventions, or quality policies into SpecAI itself. Read and follow
those rules from the consuming repository when working there. SpecAI owns only
the generic SDD lifecycle, its six-document contract, verification/acceptance
gates, and its own distribution/testing infrastructure.
