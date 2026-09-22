#!/usr/bin/env python3
"""Validate task file scope, criterion mapping, and task-local verification guidance."""

from __future__ import annotations

import re
import sys
from pathlib import Path


TASK_HEADER = re.compile(r"^#{2,3} (?:Task\s+|T)?\d+\b.*$", re.MULTILINE)
SECTION_HEADER = re.compile(r"^#{1,6} .*$", re.MULTILINE)
DIRECT_FIELD = re.compile(r"^[ \t]*\*\*([^*\r\n:]+):\*\*[ \t]*(.*)$", re.MULTILINE)
CONTRACT_FIELD = re.compile(r"^[ \t]*-[ \t]*\*\*(Target|Location|Current|Change|Assertion|Deferred):\*\*[ \t]*(.*?)\s*$", re.MULTILINE)
BACKTICKED_ENTRY = re.compile(r"`([^`]+)`")
COMPACT_FIELDS = ("Change", "Depends On", "Parallelizable", "Run", "Expected", "Status")


def fail(path: Path, task_number: int, message: str) -> str:
    return f"{path}: task {task_number}: {message}"


def section(block: str, title: str) -> str:
    matches = [match for match in DIRECT_FIELD.finditer(block) if match.group(1) == title]
    if len(matches) != 1:
        return ""
    field = matches[0]
    start = field.end()
    boundaries = [match.start() for match in DIRECT_FIELD.finditer(block, start)]
    heading = SECTION_HEADER.search(block, start)
    if heading:
        boundaries.append(heading.start())
    end = min(boundaries, default=len(block))
    inline_value = field.group(2).strip()
    remainder = block[start:end]
    return f"{inline_value}\n{remainder}" if inline_value else remainder


def direct_field_matches(block: str, title: str) -> list[re.Match[str]]:
    return [match for match in DIRECT_FIELD.finditer(block) if match.group(1) == title]


def compact_task_errors(path: Path, index: int, metadata: str) -> list[str]:
    errors: list[str] = []
    for name in COMPACT_FIELDS:
        matches = direct_field_matches(metadata, name)
        if len(matches) != 1 or not matches[0].group(2).strip():
            errors.append(fail(path, index, f"compact task requires one non-empty {name} field"))
    run = direct_field_matches(metadata, "Run")
    if len(run) == 1 and not re.fullmatch(r"`[^`]+`", run[0].group(2).strip()):
        errors.append(fail(path, index, "Run must be one exact backticked command"))
    parallel = direct_field_matches(metadata, "Parallelizable")
    if len(parallel) == 1 and parallel[0].group(2).strip().lower() not in {"yes", "no"}:
        errors.append(fail(path, index, "Parallelizable must be yes or no"))
    status = direct_field_matches(metadata, "Status")
    if len(status) == 1 and status[0].group(2).strip().lower() not in {"pending", "in_progress", "completed"}:
        errors.append(fail(path, index, "Status must be pending, in_progress, or completed"))
    return errors


def validate(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    headers = list(TASK_HEADER.finditer(text))
    if not headers:
        return [f"{path}: no numbered task entries found"]

    errors: list[str] = []
    for index, header in enumerate(headers, start=1):
        end = headers[index].start() if index < len(headers) else len(text)
        block = text[header.end() : end]

        files = BACKTICKED_ENTRY.findall(section(block, "Files"))
        if not files:
            errors.append(fail(path, index, "Files must list exact backticked paths"))
        elif any("..." in entry or "<" in entry or "[" in entry for entry in files):
            errors.append(fail(path, index, "Files must not contain path placeholders"))

        first_heading = SECTION_HEADER.search(block)
        metadata = block[: first_heading.start()] if first_heading else block
        criteria_matches = [match for match in direct_field_matches(metadata, "Criteria")]
        if len(criteria_matches) != 1 or not re.findall(r"\bC\d+\b", criteria_matches[0].group(2) if criteria_matches else ""):
            errors.append(fail(path, index, "Criteria must be an exact field in the task block and map to one or more verification IDs such as C1"))

        compact = not section(block, "Implementation Contract") and any(
            direct_field_matches(metadata, name) for name in COMPACT_FIELDS
        )
        if compact:
            errors.extend(compact_task_errors(path, index, metadata))
        else:
            contract = section(block, "Implementation Contract")
            if not contract:
                errors.append(fail(path, index, "missing Implementation Contract"))
            else:
                field_matches = CONTRACT_FIELD.findall(contract)
                names = [name for name, _ in field_matches]
                for name in set(names):
                    values = [value.strip() for field_name, value in field_matches if field_name == name]
                    if len(values) > 1:
                        errors.append(fail(path, index, f"Implementation Contract contains duplicate {name} fields"))
                    if any(not value for value in values):
                        errors.append(fail(path, index, f"Implementation Contract {name} must not be empty"))
                    if name in {"Target", "Location"} and any("..." in value or "<" in value or "[" in value for value in values):
                        errors.append(fail(path, index, f"{name} must not contain a placeholder"))

            steps = section(block, "Steps").strip()
            tdd_contract = section(block, "TDD / contrato rojo-verde").strip()
            if not steps and not tdd_contract:
                errors.append(fail(path, index, "task must describe verification in Steps or TDD / contrato rojo-verde"))

    return errors


def main(argv: list[str]) -> int:
    if not argv:
        print("usage: validate-task-contract.py TASKS.md [TASKS.md ...]", file=sys.stderr)
        return 2

    errors: list[str] = []
    for argument in argv:
        path = Path(argument)
        if not path.is_file():
            errors.append(f"{path}: file not found")
            continue
        errors.extend(validate(path))

    if errors:
        print("task contract: FAIL", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("task contract: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
