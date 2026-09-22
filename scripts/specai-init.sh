#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
PROJECT_ROOT="${SPECIAI_ROOT:-$(cd "$SCRIPT_DIR/.." && pwd -P)}"
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/specai"
CONFIG_FILE="$CONFIG_DIR/config.json"
PROJECT_SPECS_DIR="$PROJECT_ROOT/docs/specai/project"
DRY_RUN=false
SCOPE=""

usage() {
  printf 'Usage: %s [--dry-run] [--scope PATH]\n' "$0" >&2
}

while (($#)); do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    --scope)
      [[ $# -ge 2 && -n "$2" ]] || { usage; exit 2; }
      SCOPE="$2"
      shift 2
      ;;
    *) usage; exit 2 ;;
  esac
done

if [[ "$DRY_RUN" == true ]]; then
  printf 'Would ensure config: %s\n' "$CONFIG_FILE"
  printf 'Would ensure project docs: %s\n' "$PROJECT_SPECS_DIR"
else
  mkdir -p "$CONFIG_DIR" "$PROJECT_SPECS_DIR"
  if [[ ! -e "$CONFIG_FILE" ]]; then
    printf '{\n  "language": "auto"\n}\n' > "$CONFIG_FILE"
    chmod 600 "$CONFIG_FILE" 2>/dev/null || true
  fi
  python3 - "$CONFIG_FILE" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
config = json.loads(path.read_text(encoding="utf-8"))
changed = False
for key in ("agentModels", "taskComplexity", "seniorMode"):
    changed |= key in config
    config.pop(key, None)
if changed:
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
PY
  printf 'Config ready: %s\n' "$CONFIG_FILE"
  printf 'Project docs ready: %s\n' "$PROJECT_SPECS_DIR"
fi

if [[ -n "$SCOPE" ]]; then
  if [[ "$SCOPE" == /* || "$SCOPE" == .. || "$SCOPE" == ../* || "$SCOPE" == */../* ]]; then
    printf 'Invalid scope (must be a repository-relative path): %s\n' "$SCOPE" >&2
    exit 1
  fi
  scope_path="$(realpath "$PROJECT_ROOT/$SCOPE")"
  project_root_real="$(realpath "$PROJECT_ROOT")"
  case "$scope_path" in
    "$project_root_real"/*) ;;
    *) printf 'Scope resolves outside the repository: %s\n' "$SCOPE" >&2; exit 1 ;;
  esac
  [[ -e "$scope_path" ]] || { printf 'Scope does not exist: %s\n' "$SCOPE" >&2; exit 1; }
  name="$(basename "$scope_path")"
  matching_spec=""
  shopt -s nullglob
  for spec in "$PROJECT_SPECS_DIR"/*.md; do
    if [[ "$(basename "$spec")" == *"$name"* ]]; then
      matching_spec="$spec"
      break
    fi
  done
  shopt -u nullglob
  if [[ -n "$matching_spec" ]]; then
    printf 'PROJECT_SPEC_FOUND: %s (%s)\n' "$SCOPE" "$matching_spec"
  else
    printf 'PROJECT_SPEC_MISSING: %s\n' "$SCOPE"
    printf 'Action required: review this unit and propose a focused project spec before implementation.\n'
  fi
fi

printf 'SpecAI uses each platform’s native generic agent dispatch; no agent roles are installed.\n'
