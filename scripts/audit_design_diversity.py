#!/usr/bin/env python3
"""Audit direction distinctness and an optional user-provided style history."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Optional


AXES = (
    "palette_family",
    "typography_archetype",
    "layout_archetype",
    "navigation_archetype",
    "component_density",
    "shape_language",
    "imagery_motion_strategy",
)
NON_COLOR_AXES = AXES[1:]
MIN_TOTAL_DIFFERENCES = 4
MIN_NON_COLOR_DIFFERENCES = 3
HISTORY_MINIMUM = 5
HISTORY_REPEAT_RATIO = 0.6


class AuditInputError(ValueError):
    """Raised when an input record does not match the documented format."""


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise AuditInputError(f"Cannot read JSON from {path}: {error}") from error
    if not isinstance(value, dict):
        raise AuditInputError(f"Expected a JSON object in {path}")
    return value


def _normalise(value: Any, label: str, index: int) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AuditInputError(f"Direction {index} must have a non-empty {label}")
    return re.sub(r"\s+", " ", value.strip().casefold())


def _directions(
    document: dict[str, Any],
    source: str,
    expected_count: Optional[int],
    *,
    unique_ids: bool,
) -> list[dict[str, Any]]:
    entries = document.get("directions")
    if not isinstance(entries, list):
        raise AuditInputError(f"{source} must contain a 'directions' array")
    if expected_count is not None and len(entries) != expected_count:
        raise AuditInputError(
            f"{source} must contain exactly {expected_count} directions; found {len(entries)}"
        )

    normalized: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            raise AuditInputError(f"Direction {index} in {source} must be an object")
        direction_id = _normalise(entry.get("id"), "id", index)
        if unique_ids and direction_id in seen_ids:
            raise AuditInputError(f"Duplicate direction id {direction_id!r} in {source}")
        seen_ids.add(direction_id)
        values = {axis: _normalise(entry.get(axis), axis, index) for axis in AXES}
        normalized.append({"id": direction_id, **values})
    return normalized


def audit(
    directions_doc: dict[str, Any],
    history_doc: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    current = _directions(
        directions_doc, "directions file", expected_count=3, unique_ids=True
    )
    findings: list[dict[str, str]] = []
    comparisons: list[dict[str, Any]] = []

    for left_index, left in enumerate(current):
        for right in current[left_index + 1:]:
            differing = [axis for axis in AXES if left[axis] != right[axis]]
            non_color_differing = [
                axis for axis in NON_COLOR_AXES if left[axis] != right[axis]
            ]
            passed = (
                len(differing) >= MIN_TOTAL_DIFFERENCES
                and len(non_color_differing) >= MIN_NON_COLOR_DIFFERENCES
            )
            comparisons.append({
                "directions": [left["id"], right["id"]],
                "different_axes": differing,
                "different_non_color_axes": non_color_differing,
                "passed": passed,
            })
            if not passed:
                findings.append({
                    "severity": "error",
                    "code": "directions_too_similar",
                    "message": (
                        f"Directions {left['id']} and {right['id']} differ on "
                        f"{len(differing)} total axes and {len(non_color_differing)} "
                        f"non-color axes; require at least {MIN_TOTAL_DIFFERENCES} "
                        f"and {MIN_NON_COLOR_DIFFERENCES}."
                    ),
                })

    history_count = 0
    history_status = "not_provided"
    if history_doc is not None:
        history = _directions(
            history_doc, "history file", expected_count=None, unique_ids=False
        )
        history_count = len(history)
        history_status = "checked" if history_count >= HISTORY_MINIMUM else "insufficient_history"
        if history_count >= HISTORY_MINIMUM:
            for axis in AXES:
                counts = Counter(direction[axis] for direction in history)
                label, count = counts.most_common(1)[0]
                if count / history_count >= HISTORY_REPEAT_RATIO:
                    findings.append({
                        "severity": "warning",
                        "code": "historical_style_repetition",
                        "message": (
                            f"'{label}' appears in {count}/{history_count} historical "
                            f"directions for {axis}. Reconsider it with project-specific "
                            "rationale; this is a review warning, not a ban."
                        ),
                    })

    has_errors = any(item["severity"] == "error" for item in findings)
    has_warnings = any(item["severity"] == "warning" for item in findings)
    return {
        "status": (
            "needs_revision" if has_errors
            else "review_warnings" if has_warnings
            else "distinctness_checks_passed"
        ),
        "current_direction_count": len(current),
        "historical_direction_count": history_count,
        "historical_comparison": history_status,
        "comparisons": comparisons,
        "findings": findings,
        "limitations": [
            "This checks labels and pairwise diversity, not visual quality, accessibility, originality, or rendered output.",
            "Historical checks are skipped when fewer than five prior directions are supplied.",
            "A repeated visual choice may be correct when justified by brand, task, platform, safety, or accessibility evidence.",
        ],
    }


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--directions",
        type=Path,
        required=True,
        help="JSON file containing the current three directions",
    )
    parser.add_argument(
        "--history",
        type=Path,
        help="Optional user-maintained historical direction ledger",
    )
    args = parser.parse_args(argv)

    try:
        directions_doc = _read_json(args.directions)
        history_doc = _read_json(args.history) if args.history else None
        result = audit(directions_doc, history_doc)
    except AuditInputError as error:
        print(f"Design diversity audit stopped: {error}", file=sys.stderr)
        return 2

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["status"] == "needs_revision" else 0


if __name__ == "__main__":
    raise SystemExit(main())
