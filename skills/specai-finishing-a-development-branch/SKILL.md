---
name: specai-finishing-a-development-branch
description: "Use when finishing an accepted SpecAI feature through /specai-finish after global verification and recorded user acceptance."
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.0"
---

# SpecAI Finish

Ejecutar solo tras la aceptación explícita del Gate UA y los PASS globales. La invocación explícita de `/specai-finish` constituye el permiso explícito del usuario para ejecutar este paquete ordenado, sin pedir aprobaciones intermedias: aplicar los deltas aprobados de documentación del proyecto, archivar los seis documentos de la feature, crear un commit de cierre acotado, subir la rama actual y crear una PR sin fusionarla. Conservar la rama. La fusión o el borrado requieren una petición explícita aparte.

Before acting, validate the Feature-ID, current feature branch, one global review and verifier `PASS`, and all six feature documents (`-prd.md`, `-spec.md`, `-designs.md`, `-plan.md`, `-tasks.md`, `-verify.md`). The global review includes spec and design compliance; no separate compliance review is required. Confirm that the HTD in `verify.md` is recorded as presented and that explicit user acceptance after presentation—including its timestamp and exact response—is recorded. If any precondition fails, stop before acting and report what is missing.

Preview approved deltas, then apply only those to `docs/specai/project/`. Archive exactly the six feature documents. Scope the commit to this finish package, excluding unrelated changes. Verify each stage before starting the next publication action: applied deltas, archive contents, commit scope, pushed branch state, then PR status. Use documented repository mechanisms for commit, push, and PR creation; do not invent script commands.

Use these script invocations for their stated stages: `bash scripts/specai-finish.sh preflight <Feature-ID>`, `bash scripts/specai-finish.sh preview <Feature-ID>`, and `bash scripts/specai-finish.sh archive <Feature-ID> --confirm-archive`.

On any failure or uncertain outcome, report the known state and stop; do not proceed to the next action.
