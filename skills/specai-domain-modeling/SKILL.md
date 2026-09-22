---
name: specai-domain-modeling
description: >-
  Maintain shared domain terminology and durable architecture decisions during
  design and implementation.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
license: MIT
---

# Domain modeling

Keep project language precise and record durable architectural choices without duplicating feature documents.

## Glossary

Maintain a root CONTEXT.md with one-line definitions and important relationships. Use terms present in the codebase or established during design; choose a canonical term when synonyms collide. Ensure each project has a glossary and update it when domain language changes.

## ADRs

Record consequential, non-obvious trade-offs in docs/adr/YYYYMMDD-<slug>.md or the established project ADR folder. Do not create ADRs for obvious conventions, trivial changes, or decisions already captured by the tech-stack choice.

Include context, the chosen decision, alternatives, and consequences. Mark new decisions proposed; mark them accepted when implemented. Accepted ADRs are history: revise through a superseding ADR, not by rewriting the decision.

Load this helper during grounded design when domain terms or durable trade-offs arise, and during implementation only when terminology or a decision changes. Keep the glossary aligned with code names and reference ADRs rather than copying them into feature documents.

During `grill-me`, load this helper only when domain terms or durable architectural decisions need recording.
