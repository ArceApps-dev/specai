#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
CONFIG_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/specai/config.json"
JSON=false
FIX=false
for arg in "$@"; do
  case "$arg" in
    --json) JSON=true ;;
    --fix) FIX=true ;;
    *) printf 'Usage: %s [--json] [--fix]\n' "$0" >&2; exit 2 ;;
  esac
done

if [[ "$FIX" == true ]]; then
  bash "$ROOT/scripts/specai-init.sh"
fi

checks=()
ok=0
warn=0
fail=0
record() {
  local status="$1" message="$2"
  checks+=("$status|$message")
  case "$status" in
    ok) ((ok+=1)) ;;
    warn) ((warn+=1)) ;;
    fail) ((fail+=1)) ;;
  esac
}

if [[ -f "$CONFIG_FILE" ]] && python3 -m json.tool "$CONFIG_FILE" >/dev/null 2>&1; then
  record ok "Config valid: $CONFIG_FILE"
else
  record fail "Config missing or invalid: $CONFIG_FILE (run scripts/specai-init.sh)"
fi

for skill in specai-bootstrap specai-grill-me specai-write-prd specai-propose specai-plan specai-subagent-driven-development specai-test-driven-development specai-verification-before-completion specai-finishing-a-development-branch; do
  if [[ -f "$ROOT/skills/$skill/SKILL.md" ]]; then
    record ok "Skill present: $skill"
  else
    record fail "Required skill missing: $skill"
  fi
done

if [[ -d "$ROOT/docs/specai/project" ]]; then
  record ok "Project documentation present: docs/specai/project/"
else
  record warn "Project documentation missing: docs/specai/project/ (run /specai-init)"
fi

if [[ "$JSON" == true ]]; then
  python3 - "$ok" "$warn" "$fail" "${checks[@]}" <<'PY'
import json
import sys
ok, warn, fail = map(int, sys.argv[1:4])
checks = []
for item in sys.argv[4:]:
    status, message = item.split("|", 1)
    checks.append({"status": status, "msg": message})
print(json.dumps({"ok": ok, "warn": warn, "fail": fail, "checks": checks}, ensure_ascii=False))
PY
else
  printf '\nSpecAI doctor: %s ok, %s warnings, %s failures\n' "$ok" "$warn" "$fail"
  printf 'SpecAI uses native generic workers; no role-specific agent setup is required.\n'
fi

((fail == 0))
