# SpecAI project guidance

SpecAI is a lightweight toolkit for AI-assisted software development. Skills
are the canonical source for agent guidance; this file contains only stable
repository conventions, not the feature workflow.

- Keep changes scoped to the request and follow the surrounding style.
- Prefer the smallest clear solution; preserve existing behavior unless asked.
- Keep public documentation available in English and Spanish.
- Write new feature documentation in the user's active language unless the
  project configuration explicitly selects another language.
- SpecAI does not define persistent agent roles or per-role model settings;
  platform-native generic workers may be used when available.


## Agent/model boundary

Do not introduce agent/model infrastructure into SpecAI. Native workers are an optional platform execution detail only. Do not add named roles, worker profiles, model/provider defaults, routing tables, rosters, lifecycle scripts, or task metadata such as `Parallelizable`. Any bounded worker usage must be expressed as a plain instruction at execution time.
