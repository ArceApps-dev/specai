---
name: specai-improve-codebase-architecture
description: "Audit architectural friction and produce a concise visual report."
command: "/specai-audit-architecture"
---

# Architecture audit

Inspect repository entry points, structure, responsibilities, and module boundaries. Look for:

- Shallow wrappers or over-divided packages that add indirection without useful behavior.
- Low locality: one logical change routinely touches distant modules.
- Leaky seams: callers depend on implementation details instead of stable interfaces.

Report only evidence-backed, actionable friction. For each finding, name affected paths, explain the maintenance cost, and show current and proposed structure with a Mermaid diagram. Do not turn preferences into findings.

Write a standalone Markdown report at docs/specai/architecture-audit-report.md or, when appropriate, temporary specai-architecture-report.md. Include a short health summary and a before/after diagram per recommendation. Link the report and tell the user how to preview Mermaid in their editor. The audit does not modify application architecture.
