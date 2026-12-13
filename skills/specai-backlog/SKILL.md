---
name: specai-backlog
description: Use cuando el usuario invoque /specai-backlog, consulte planes pendientes o seleccione una feature del backlog para decidir si implementarla.
command: false
metadata:
  author: ArceApps SpecAI
  version: "1.3"
---

# Visor y selector de backlog

Lee `.specai/backlog.json`, reconcilia su estado con `docs/specai/` y presenta features completas como planes seleccionables. El contrato normativo completo de estados, reconciliación, idempotencia y colisiones vive en `docs/specai/project/specai-backlog-and-finish.md`.

## Contrato mínimo por entrada

Cada entrada identifica una feature fechada con `feature_id` (`YYYYMMDD-slug`), `feature_dir` (carpeta activa `docs/specai/<feature_id>/` o archivada `docs/specai/feature/<feature_id>/`), `plan_dir` (ruta al `-plan.md` dentro de `feature_dir`) y `status` wire en `{backlog, in_progress, verifying, ready_to_finish, done}` (`in-progress` solo se normaliza durante `sync`).

Ante duplicados, rutas huérfanas o conflictos de estado, detener la reconciliación e informar al usuario sin sobrescribir silenciosamente.

## Consulta (`/specai-backlog` y `--done`)

1. Reconciliar `.specai/backlog.json` contra las carpetas activa y archive e informar cualquier conflicto antes de listar.
2. Excluir `done` salvo que se pase `--done`.
3. Mostrar lista numerada con estado, `feature_id`, `feature_dir`, `plan_dir` y resumen del plan. Si no hay pendientes, mostrar `BACKLOG — vacío. No hay planes pendientes.`

## Selección e implementación

Seleccionar un elemento de backlog no crea una rama hasta que el usuario elige implementar.

1. Resolver la entrada por número o `feature_id` y leer el plan desde `plan_dir`.
2. Ofrecer la elección explícita: mantener en backlog o implementar.
3. Si se mantiene en backlog, conservar `feature_dir` y actualizar solo la proyección del backlog sin crear rama, worktree ni ejecutar operaciones Git.
4. Solo si el usuario elige implementar, pasar `status` a `in_progress`, crear la rama `feature/<reponame>_<feature-slug>` y delegar en `specai-executing-plans`.

## Integración con el flujo

El backlog almacena planes completos, no tareas sueltas. La verificación actualiza a `verifying` o `ready_to_finish`; el finish autorizado pasa a `done` y archiva los seis documentos de la feature.
