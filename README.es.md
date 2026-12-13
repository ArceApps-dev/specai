# SpecAI

> **Idiomas:** [English](README.md) | [Español](README.es.md)

Las reglas específicas del proyecto consumidor —producto, branding, dominio, despliegue o contenido— permanecen en ese repositorio; SpecAI no las incorpora.
SpecAI es un flujo SDD ligero, basado en skills y agnóstico del proyecto para aclarar, planificar,
implementar y verificar cambios de software. Mantiene seis documentos breves de
la feature durante el trabajo y aprovecha las herramientas nativas de cada
plataforma.

## Flujo normal

`/specai-plan` es el único punto de entrada normal para una feature:

1. Aclarar la petición. Si todavía es una idea, hacer brainstorming; después,
   usar `specai-grill-me` para cerrar alcance, diseño, casos límite y
   verificación.
2. Redactar una PRD breve y obtener su aprobación.
3. `/specai-write-propose` crea `spec.md`, `designs.md`, `plan.md`, `tasks.md`
   y `verify.md`. Se presenta una única propuesta concisa para aprobarla y
   elegir entre implementar o guardarla en backlog.
4. Para implementar, trabajar en una rama/worktree aislada. Cada tarea usa TDD
   útil, actualiza los documentos vivos y termina en un commit acotado que
   incluye esa tarea y su documentación. Por defecto se trabaja directamente;
   si la plataforma ofrece workers nativos, pueden usarse solo como detalle de
   ejecución para trabajo acotado y realmente independiente.
5. Al terminar las tareas, ejecutar un único gate global de compilación,
   revisión y verificación de aceptación. Si falla, conservar los criterios,
   corregir y repetir el gate al cerrar el lote correctivo.
6. Presentar los pasos de aceptación manual de `verify.md`. Cuando el usuario
   acepte, `/specai-finish` actualiza la documentación global aprobada, archiva
   los seis documentos, hace commit y push de la rama y crea una PR, sin
   fusionarla ni borrar la rama.

Los seis documentos vivos son `prd.md`, `spec.md`, `designs.md`, `plan.md`,
`tasks.md` y `verify.md`. Cada uno tiene una función distinta: deben ser breves
y no repetir decisiones. La documentación funcional permanente del proyecto
vive en `docs/specai/project/`.

## Instalación

### OpenCode

Añade el plugin a `opencode.json` y reinicia OpenCode:

```json
{"plugin": ["specai@git+https://github.com/ArceApps/specai.git"]}
```

El plugin proporciona las skills y los comandos; no hay que instalar agentes.
Consulta [`docs/README.opencode.md`](docs/README.opencode.md).

### Antigravity

Ejecuta `./specai install`, reinicia Antigravity y empieza con
`/specai-plan`. El plugin proyecta las skills canónicas y usa las herramientas
nativas de Antigravity.

### Otras plataformas compatibles

Usa la integración nativa de plugins o skills de la plataforma. SpecAI no define
roles de agente, perfiles de worker, modelos/proveedores por defecto, tablas de
routing ni ciclos de vida de workers. Cualquier worker nativo es una decisión de
ejecución de la plataforma o del usuario y recibe solo instrucciones de la tarea.

## Comandos

| Comando | Para qué sirve |
|---|---|
| `/specai-plan` | Flujo normal completo de una feature |
| `/specai-mini` | Flujo breve para un cambio pequeño y aislado |
| `/specai-explore` | Explorar opciones sin crear documentos de feature |
| `/specai-write-propose` | Crear los cinco documentos tras aprobar la PRD |
| `/specai-verify` | Verificar el trabajo contra los criterios de aceptación |
| `/specai-iterate` | Registrar feedback y añadir trabajo correctivo |
| `/specai-finish` | Cerrar una feature aceptada y crear una PR |
| `/specai-backlog` | Elegir una propuesta guardada para más adelante |
| `/specai-init` | Asegura `docs/specai/project/` y opcionalmente comprueba una unidad acotada |

Los demás comandos específicos (`/specai-review`, `/specai-audit`) aparecen en `commands/`, y la guía breve está disponible mediante la skill `specai-help`.

## Documentación del proyecto

`docs/specai/project/` mantiene el mapa funcional del proyecto. La
documentación duradera de comportamiento, APIs, datos y arquitectura vive allí;
actualiza la página correspondiente cuando una implementación cambie cómo
funciona el proyecto. Los documentos de feature describen solo su propuesta y
ejecución.

## Comprobaciones de desarrollo

```bash
bash tests/specai-flow-contracts/run-all.sh
bash scripts/specai-evals.sh --strict
```

Los tests deben demostrar comportamiento observable real en la frontera
modificada. Para documentación, configuración y eliminaciones, usa
validadores/comprobaciones directas, no tests de comportamiento artificiales.
