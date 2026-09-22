# SpecAI

> **Languages:** [English](README.md) | [Español](README.es.md)

SpecAI is a lightweight, skill-based workflow for clarifying, planning,
implementing, and verifying software changes. It keeps six concise feature
documents alive during the work and uses each coding platform's native tools.

## The normal flow

`/specai-plan` is the single entry point for a feature:

1. Clarify the request. If the task is still an idea, brainstorm first; then
   use `specai-grill-me` to settle scope, design, edge cases, and verification.
2. Write a brief PRD and get the user's approval.
3. `/specai-write-propose` creates `spec.md`, `designs.md`, `plan.md`,
   `tasks.md`, and `verify.md`. Present one concise proposal for approval and
   the choice to implement or save it to backlog.
4. For implementation, work on an isolated feature branch/worktree. Implement
   each task with useful TDD, update the living task documents, and make one
   scoped commit containing that task and its documentation. Independent tasks
   may use up to three native generic workers in parallel; do not install
   persistent SpecAI agent roles.
5. After all tasks, run one global build, review, and acceptance-verification
   gate. If it fails, preserve the criteria, fix the issue, and rerun the gate
   after the corrective batch.
6. Present the manual acceptance steps from `verify.md`. After the user accepts,
   `/specai-finish` applies approved project-document updates, archives the six
   feature documents, commits, pushes the branch, and opens a PR without merging
   or deleting the branch.

The six living documents are `prd.md`, `spec.md`, `designs.md`, `plan.md`,
`tasks.md`, and `verify.md`. They have distinct purposes; keep them brief and
avoid repeating the same decisions. Project-wide functional documentation is
maintained separately in `docs/specai/project/`.

## Install

### OpenCode

Add the plugin to `opencode.json` and restart OpenCode:

```json
{"plugin": ["specai@git+https://github.com/ArceApps/specai.git"]}
```

The plugin provides skills and commands; no agent setup is needed. See
[`docs/README.opencode.md`](docs/README.opencode.md).

### Antigravity

Run `./specai install`, restart Antigravity, and start with `/specai-plan`.
The plugin projects the canonical skills and uses Antigravity's native tools.

### Other supported platforms

Use the platform's native SpecAI plugin or skill integration. Generic native
workers are optional and used only when parallel tasks are genuinely
independent. SpecAI does not install named agent profiles or assign models by
role.

## Commands

| Command | Purpose |
|---|---|
| `/specai-plan` | Normal end-to-end feature flow |
| `/specai-mini` | Short flow for a small, isolated change |
| `/specai-explore` | Discuss an approach without creating feature documents |
| `/specai-write-propose` | Create the five proposal documents after PRD approval |
| `/specai-verify` | Verify work against the feature acceptance criteria |
| `/specai-iterate` | Record user feedback and add corrective work |
| `/specai-finish` | Close an accepted feature and open a PR |
| `/specai-backlog` | Select a proposal saved for later |
| `/specai-init` | Initialize general settings and project-doc folders |
| `/specai-config` | View or update general settings |
| `/specai-help` | Show the concise command guide |

Other focused commands are listed in `commands/` and the help skill.

## Project documentation

`docs/specai/project/` is the maintained functional map of the project. Keep
durable behavior, APIs, data, and architectural decisions there; update the
relevant page when implementation changes how the project works. Feature docs
describe only the proposal and execution of that feature.

## Development checks

```bash
bash tests/specai-flow-contracts/run-all.sh
bash scripts/specai-evals.sh --strict
```

Tests should prove real observable behavior at the changed boundary. For
documentation, configuration, and removal work, use direct validators and
checks instead of artificial behavior tests.
