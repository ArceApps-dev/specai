#!/usr/bin/env python3
"""Validate the goal-level acceptance and recovery contract in a verify file."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


CRITERION_HEADER = re.compile(r"^### (C\d+)\b.*$", re.MULTILINE)
TASK_HEADER = re.compile(r"^#{2,3} (?:Task\s+|T)?\d+\b.*$", re.MULTILINE)
FIELD = re.compile(r"^\s*-?\s*\*\*(Goal ID|Goal|Goal completion invariant|Status|Requirement|Criterion type|Invariant|Verification seam|Given|When|Then|Tasks|Verification command|Expected|Evidence|Verifier verdict|Last verified HEAD|Open failures|Corrective loop):\*\*\s*(.+)$", re.MULTILINE)
EVIDENCE_FIELD = re.compile(r"(?:^|;)\s*(HEAD|kind|basis|command|test|seam|result|observed)\s*=\s*([^;]+)", re.IGNORECASE)
DIRECT_TASK_FIELD = re.compile(r"^[ \t]*\*\*(Criteria|Status):\*\*[ \t]*(.*)$", re.MULTILINE)

CRITERION_FIELDS = (
    "Requirement",
    "Criterion type",
    "Invariant",
    "Verification seam",
    "Given",
    "When",
    "Then",
    "Tasks",
    "Evidence",
    "Status",
)
OPTIONAL_CRITERION_FIELDS = ("Verification command", "Expected")
COMPACT_CRITERION_FIELDS = (
    "Criterion type", "Verification seam", "Given", "When", "Then",
    "Verification command", "Evidence", "Status",
)
VALID_CRITERION_STATUS = {"PENDING", "PASS", "FAIL", "UNVERIFIED"}
VALID_GOAL_STATUS = {"OPEN", "VERIFYING", "BLOCKED", "PASS"}
VALID_CRITERION_TYPES = {"BEHAVIOR", "ARCHITECTURE", "INTEGRATION", "VISUAL", "MECHANICAL", "NONFUNCTIONAL", "SECURITY", "DOCUMENTATION"}
BEHAVIORAL_CRITERION_TYPES = {"BEHAVIOR", "INTEGRATION", "VISUAL"}
VALID_EVIDENCE_KINDS = {"STATIC", "TEST", "INTEGRATION", "RUNTIME", "RUNTIME_UNVERIFIED"}
VALID_BEHAVIOR_KINDS = {"TEST", "INTEGRATION", "RUNTIME"}
REPO_ROOT = Path(__file__).resolve().parents[1]
FEATURE_DOC_PATH = re.compile(
    r"^docs/specai/(?:feature/)?[0-9]{8}-[a-z0-9-]+/[0-9]{8}-[a-z0-9-]+-(?:prd|spec|designs|plan|tasks|verify)\.md$"
)


def normalize_seam(text: str) -> str:
    cleaned = text.replace("`", "").casefold()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip(" \t\r\n.,;:'\"()[]")


def resolve_repo_root(path: Path) -> Path:
    search_dir = path.resolve().parent
    try:
        result = subprocess.run(
            ["git", "-C", str(search_dir), "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return REPO_ROOT
    resolved = result.stdout.strip()
    return Path(resolved) if resolved else REPO_ROOT


def is_verification_doc_path(rel_path: str, verify_rel_path: str | None) -> bool:
    normalized = rel_path.replace("\\", "/")
    if verify_rel_path is not None and normalized == verify_rel_path:
        return True
    if normalized == ".specai/backlog.json":
        return True
    if FEATURE_DOC_PATH.fullmatch(normalized):
        return True
    if verify_rel_path is not None:
        rel = Path(normalized)
        verify_rel = Path(verify_rel_path)
        if rel.parent == verify_rel.parent and rel.name in {"verify.md", "plan.md", "tasks.md"}:
            return True
    return False


def check_head_freshness(repo_root: Path, recorded: str, current: str, verify_path: Path) -> str | None:
    if recorded == current:
        return None
    try:
        ancestor = subprocess.run(
            ["git", "-C", str(repo_root), "merge-base", "--is-ancestor", recorded, current],
            capture_output=True,
            text=True,
        )
    except OSError:
        return f"could not verify ancestry for HEAD {recorded}"
    if ancestor.returncode != 0:
        return f"HEAD {recorded} is not a valid ancestor of current HEAD {current}"

    try:
        diff = subprocess.run(
            ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "diff", "--name-only", f"{recorded}..{current}"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return f"could not inspect changes between {recorded} and current HEAD {current}"

    try:
        verify_rel_path: str | None = verify_path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        verify_rel_path = None

    changed_files = [line.strip() for line in diff.stdout.splitlines() if line.strip()]
    non_doc_changes = [item for item in changed_files if not is_verification_doc_path(item, verify_rel_path)]
    if non_doc_changes:
        return (
            f"HEAD {recorded} is stale relative to current HEAD {current}; "
            f"non-verification files changed: {', '.join(non_doc_changes)}"
        )
    return None


def error(path: Path, message: str) -> str:
    return f"{path}: {message}"


def field_values(text: str) -> dict[str, str]:
    return {name: values[-1].strip() for name, values in field_occurrences(text).items()}


def field_occurrences(text: str) -> dict[str, list[str]]:
    values: dict[str, list[str]] = {}
    for name, value in FIELD.findall(text):
        values.setdefault(name, []).append(value)
    return values


def evidence_values(text: str) -> dict[str, list[str]]:
    values: dict[str, list[str]] = {}
    for name, value in EVIDENCE_FIELD.findall(text):
        values.setdefault(name.lower(), []).append(value.strip().strip("`"))
    return values


def current_head(repo_root: Path = REPO_ROOT) -> str | None:
    try:
        result = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "--verify", "HEAD^{commit}"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    head = result.stdout.strip().lower()
    return head if re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", head) else None


def validate_pass_evidence(
    path: Path,
    criterion_id: str,
    criterion_type: str,
    values: dict[str, str],
    current: str | None,
    repo_root: Path = REPO_ROOT,
) -> list[str]:
    errors: list[str] = []
    evidence = evidence_values(values.get("Evidence", ""))

    def one(name: str) -> str:
        entries = evidence.get(name, [])
        if len(entries) != 1:
            errors.append(error(path, f"{criterion_id}: PASS evidence must contain exactly one {name}= field"))
            return ""
        return entries[0]

    head = one("head").lower()
    kind = one("kind").upper()
    command = one("command")
    result = one("result").upper()
    observed = one("observed")

    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", head):
        errors.append(error(path, f"{criterion_id}: PASS evidence HEAD must be a full commit hash"))
    elif current is None:
        errors.append(error(path, f"{criterion_id}: current HEAD could not be resolved; PASS evidence is unverifiable"))
    else:
        freshness_error = check_head_freshness(repo_root, head, current, path)
        if freshness_error:
            errors.append(error(path, f"{criterion_id}: PASS evidence {freshness_error}"))

    if kind not in VALID_EVIDENCE_KINDS:
        errors.append(error(path, f"{criterion_id}: evidence kind must be one of {', '.join(sorted(VALID_EVIDENCE_KINDS))}"))
    elif kind == "RUNTIME_UNVERIFIED":
        errors.append(error(path, f"{criterion_id}: RUNTIME_UNVERIFIED evidence cannot support PASS"))

    expected_command = values.get("Verification command", "").strip().strip("`")
    if not command or command != expected_command:
        errors.append(error(path, f"{criterion_id}: PASS evidence command must match Verification command"))
    if result != "PASS":
        errors.append(error(path, f"{criterion_id}: PASS evidence result must be PASS"))
    if observed.lower() in {"", "pass", "ok", "none", "n/a", "pending", "true"}:
        errors.append(error(path, f"{criterion_id}: PASS evidence must record a concrete observable result"))

    if criterion_type in BEHAVIORAL_CRITERION_TYPES:
        basis = one("basis").lower()
        seam = normalize_seam(one("seam"))
        seam_contract = normalize_seam(values.get("Verification seam", ""))
        if basis != "behavioral":
            errors.append(error(path, f"{criterion_id}: behavioral PASS rejects tautological, isolated, static, and coverage-only evidence"))
        if kind not in VALID_BEHAVIOR_KINDS:
            errors.append(error(path, f"{criterion_id}: behavioral PASS requires TEST, INTEGRATION, or RUNTIME evidence"))
        test_entries = evidence.get("test", [])
        if len(test_entries) > 1:
            errors.append(error(path, f"{criterion_id}: behavioral PASS must identify at most one test"))
        if kind in {"TEST", "INTEGRATION"} and len(test_entries) != 1:
            errors.append(error(path, f"{criterion_id}: TEST or INTEGRATION evidence must identify one test"))
        if test_entries:
            test_path = test_entries[0].split("::", 1)[0]
            if not test_path or not (repo_root / test_path).is_file():
                errors.append(error(path, f"{criterion_id}: behavioral PASS test file must exist in the repository"))
            elif test_path not in command:
                errors.append(error(path, f"{criterion_id}: behavioral PASS command must execute its identified test"))
        if not seam or seam not in seam_contract:
            errors.append(error(path, f"{criterion_id}: behavioral PASS seam must match a declared Verification seam"))

    return errors


def top_level_section(text: str, title: str) -> str:
    header = re.compile(rf"^## {re.escape(title)}\s*$", re.MULTILINE)
    matches = list(header.finditer(text))
    if len(matches) != 1:
        return ""
    start = matches[0].end()
    next_section = re.search(r"^## (?!#).*$", text[start:], re.MULTILINE)
    end = start + next_section.start() if next_section else len(text)
    return text[start:end]


def criterion_blocks(text: str) -> list[tuple[str, str]]:
    acceptance = top_level_section(text, "Acceptance Criteria")
    headers = list(CRITERION_HEADER.finditer(acceptance))
    return [
        (header.group(1), acceptance[header.end() : headers[index + 1].start() if index + 1 < len(headers) else len(acceptance)])
        for index, header in enumerate(headers)
    ]


def validate_tasks(path: Path) -> tuple[list[str], set[str], dict[str, set[str]], dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    task_ids: set[str] = set()
    task_criteria: dict[str, set[str]] = {}
    task_statuses: dict[str, str] = {}
    for index, header in enumerate(TASK_HEADER.finditer(text), start=1):
        task_id_match = re.search(r"\b(T\d+)\b", header.group(0))
        task_id = task_id_match.group(1) if task_id_match else f"T{index}"
        task_ids.add(task_id)
        next_header = re.search(r"^#{2,3} (?:Task\s+|T)?\d+\b.*$", text[header.end() :], re.MULTILINE)
        block_end = header.end() + next_header.start() if next_header else len(text)
        block = text[header.end() : block_end]
        first_heading = re.search(r"^#{1,6} .*$", block, re.MULTILINE)
        metadata = block[: first_heading.start()] if first_heading else block
        matches = list(DIRECT_TASK_FIELD.finditer(metadata))
        criteria_fields = [match.group(2) for match in matches if match.group(1) == "Criteria"]
        criteria = set(re.findall(r"\bC\d+\b", criteria_fields[0])) if len(criteria_fields) == 1 else set()
        if not criteria:
            errors.append(error(path, f"{task_id}: missing exact Criteria field mapping"))
        task_criteria[task_id] = criteria
        statuses = [match.group(2).strip().lower() for match in matches if match.group(1) == "Status"]
        task_statuses[task_id] = statuses[0] if len(statuses) == 1 else ""
    if not task_ids:
        errors.append(error(path, "no numbered task entries found"))
    return errors, task_ids, task_criteria, task_statuses


def validate(path: Path, tasks_path: Path | None) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    repo_root = resolve_repo_root(path)
    head = current_head(repo_root)
    acceptance_match = re.search(r"^## Acceptance Criteria\s*$", text, re.MULTILINE)
    fields = field_values(text[:acceptance_match.start()] if acceptance_match else text)
    state_fields = field_values(top_level_section(text, "Verification State"))
    header = text[:acceptance_match.start()] if acceptance_match else text
    compact = bool(re.search(r"(?m)^\*\*Feature ID:\*\*\s*`[^`]+`\s*$", header)) and not any(
        name in fields for name in ("Goal ID", "Goal", "Goal completion invariant")
    )

    if not compact:
        for required in ("Goal ID", "Goal", "Goal completion invariant"):
            if required not in fields:
                errors.append(error(path, f"missing **{required}:**"))
    elif tasks_path is None:
        errors.append(error(path, "compact verification requires --tasks to derive criterion coverage"))

    invariant = fields.get("Goal completion invariant", "")
    if invariant and not all(token in invariant for token in ("GOAL_COMPLETE", "iff", "criterion", "task", "evidence")):
        errors.append(error(path, "Goal completion invariant must define GOAL_COMPLETE as a conjunction of criteria, tasks, and fresh evidence"))

    goal_status = fields.get("Status", "").strip("`").upper()
    if goal_status not in VALID_GOAL_STATUS:
        errors.append(error(path, "Status must be OPEN, VERIFYING, BLOCKED, or PASS"))

    blocks = criterion_blocks(text)
    if not blocks:
        errors.append(error(path, "Acceptance Criteria must contain numbered C1, C2, ... entries"))

    criterion_ids: set[str] = set()
    criterion_tasks: dict[str, set[str]] = {}
    criterion_statuses: dict[str, str] = {}
    for criterion_id, block in blocks:
        if criterion_id in criterion_ids:
            errors.append(error(path, f"{criterion_id}: duplicate criterion block"))
        criterion_ids.add(criterion_id)
        occurrences = field_occurrences(block)
        values = {name: entries[-1].strip() for name, entries in occurrences.items()}
        required_fields = COMPACT_CRITERION_FIELDS if compact else CRITERION_FIELDS
        for required in required_fields:
            if required not in values or len(occurrences.get(required, [])) != 1:
                errors.append(error(path, f"{criterion_id}: missing **{required}:**"))
        optional_fields = ("Requirement", "Invariant", "Tasks", "Expected") if compact else OPTIONAL_CRITERION_FIELDS
        for optional in optional_fields:
            if len(occurrences.get(optional, [])) > 1:
                errors.append(error(path, f"{criterion_id}: duplicate **{optional}:**"))

        criterion_type = values.get("Criterion type", "").strip("`").upper()
        if criterion_type and criterion_type not in VALID_CRITERION_TYPES:
            errors.append(error(path, f"{criterion_id}: Criterion type must be one of {', '.join(sorted(VALID_CRITERION_TYPES))}"))

        tasks = set(re.findall(r"\bT\d+\b", values.get("Tasks", "")))
        if not compact and not tasks:
            errors.append(error(path, f"{criterion_id}: Tasks must name at least one task ID"))
        criterion_tasks[criterion_id] = tasks

        command = values.get("Verification command", "")
        if command and "`" not in command:
            errors.append(error(path, f"{criterion_id}: Verification command must be exact and backticked"))
        expected = values.get("Expected", "")
        if "Expected" in occurrences and not expected.strip():
            errors.append(error(path, f"{criterion_id}: Expected must not be empty"))

        status = values.get("Status", "").strip("`").upper()
        if status and status not in VALID_CRITERION_STATUS:
            errors.append(error(path, f"{criterion_id}: Status must be PENDING, PASS, FAIL, or UNVERIFIED"))
        criterion_statuses[criterion_id] = status
        if status == "PASS" and (compact or criterion_type in BEHAVIORAL_CRITERION_TYPES or goal_status == "PASS"):
            errors.extend(
                validate_pass_evidence(
                    path,
                    criterion_id,
                    criterion_type,
                    values,
                    head,
                    repo_root,
                )
            )

    if not compact:
        coverage = top_level_section(text, "Coverage Matrix")
        if not coverage:
            errors.append(error(path, "missing ## Coverage Matrix"))
        else:
            for criterion_id in criterion_ids:
                row = re.compile(rf"^\s*\|\s*`?{re.escape(criterion_id)}`?\s*\|", re.MULTILINE)
                if not row.search(coverage):
                    errors.append(error(path, f"Coverage Matrix does not include {criterion_id}"))

    for required in ("Verifier verdict", "Last verified HEAD", "Open failures", "Corrective loop"):
        if required not in state_fields:
            errors.append(error(path, f"Verification State is missing **{required}:**"))

    verifier_verdict = state_fields.get("Verifier verdict", "").strip("`").upper()
    if verifier_verdict and verifier_verdict not in {"NOT_RUN", "PASS", "FAIL", "PARTIAL", "UNVERIFIED"}:
        errors.append(error(path, "Verifier verdict is invalid"))

    if goal_status == "PASS":
        if any(status != "PASS" for status in criterion_statuses.values()):
            errors.append(error(path, "Status PASS requires every acceptance criterion to be PASS"))
        if verifier_verdict != "PASS":
            errors.append(error(path, "Status PASS requires Verifier verdict PASS"))
        if state_fields.get("Open failures", "").strip().lower() not in {"none", "`none`"}:
            errors.append(error(path, "Status PASS requires Open failures: none"))
        if state_fields.get("Corrective loop", "").strip().lower() not in {"none", "`none`"}:
            errors.append(error(path, "Status PASS requires Corrective loop: none"))
        if state_fields.get("Last verified HEAD", "").strip().upper() in {"PENDING", "`PENDING`", "NONE", "`NONE`"}:
            errors.append(error(path, "Status PASS requires a concrete Last verified HEAD"))
        last_head = state_fields.get("Last verified HEAD", "").strip().strip("`").lower()
        if head is None:
            errors.append(error(path, "Status PASS requires a resolvable current HEAD"))
        elif not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", last_head):
            errors.append(error(path, "Status PASS requires Last verified HEAD to be a full commit hash"))
        else:
            freshness_error = check_head_freshness(repo_root, last_head, head, path)
            if freshness_error:
                errors.append(error(path, f"Status PASS Last verified {freshness_error}"))

    if tasks_path:
        task_errors, task_ids, task_criteria, task_statuses = validate_tasks(tasks_path)
        errors.extend(task_errors)
        if compact:
            criterion_tasks = {
                criterion_id: {task_id for task_id, mapped in task_criteria.items() if criterion_id in mapped}
                for criterion_id in criterion_ids
            }
            for criterion_id, mapped_tasks in criterion_tasks.items():
                if not mapped_tasks:
                    errors.append(error(path, f"{criterion_id}: no task covers this criterion"))
            if goal_status == "PASS":
                for task_id, status in task_statuses.items():
                    if status != "completed":
                        errors.append(error(tasks_path, f"{task_id}: goal PASS requires completed task status"))
        else:
            for criterion_id, mapped_tasks in criterion_tasks.items():
                missing = mapped_tasks - task_ids
                if missing:
                    errors.append(error(path, f"{criterion_id}: unknown task IDs: {', '.join(sorted(missing))}"))
        for task_id, mapped_criteria in task_criteria.items():
            unknown = mapped_criteria - criterion_ids
            if unknown:
                errors.append(error(tasks_path, f"{task_id}: unknown criterion IDs: {', '.join(sorted(unknown))}"))
            for criterion_id in mapped_criteria:
                if not compact and task_id not in criterion_tasks.get(criterion_id, set()):
                    errors.append(error(tasks_path, f"{task_id}: {criterion_id} does not list this task in the verification contract"))
        mapped_task_ids = set().union(*criterion_tasks.values()) if criterion_tasks else set()
        for task_id in task_ids - mapped_task_ids:
            errors.append(error(tasks_path, f"{task_id}: task is not covered by any verification criterion"))

    return errors


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("verify_file", type=Path)
    parser.add_argument("--tasks", type=Path)
    args = parser.parse_args(argv)

    if not args.verify_file.is_file():
        print(error(args.verify_file, "file not found"), file=sys.stderr)
        return 2
    if args.tasks and not args.tasks.is_file():
        print(error(args.tasks, "file not found"), file=sys.stderr)
        return 2

    errors = validate(args.verify_file, args.tasks)
    if errors:
        print("verification contract: FAIL", file=sys.stderr)
        for item in errors:
            print(f"- {item}", file=sys.stderr)
        return 1

    print("verification contract: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
