---
name: specai-anti-bloat
description: "Use when reviewing a diff for overengineering, auditing repository complexity, or listing // td: debt; also handles /specai-review, /specai-audit, and /specai-debt."
command: false
license: MIT
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# SpecAI Anti-Bloat

Choose the mode that matches the request:

- `/specai-review` — review a diff; use for requests to simplify a change or find what can be deleted.
- `/specai-audit` — audit the repository; use for requests to find bloat or overengineering across the project.
- `/specai-debt` — inspect `// td:` markers; use for requests about deferred simplifications or shortcuts.

Default to read-only. This skill covers complexity only; route bugs, security issues, and performance issues to regular review.

Use these five tags accurately:

- `delete` — remove unnecessary code.
- `stdlib` — use the standard library.
- `native` — use a platform or runtime feature.
- `yagni` — remove speculative or unrequested abstractions or behavior.
- `shrink` — preserve behavior with simpler code.

Keep findings concise and actionable, with file and line. For diff findings, show the proposed replacement and possible net line savings. If nothing qualifies, say: `Lean already. Ship.` For audits, rank the largest cuts first and note possible line and dependency savings. For debt, list existing `// td:` markers with file and line, the stated ceiling, and upgrade trigger. Flag and count missing triggers; never invent one. Persist results only when explicitly requested.
