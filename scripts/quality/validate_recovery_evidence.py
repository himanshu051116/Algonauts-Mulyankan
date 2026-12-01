#!/usr/bin/env python3
"""Validate recovery drill results and write a machine-readable summary.

The AWS historical CSV and subsequent CI results are separate environments.
A valid result describes only the four synthetic scenarios, not production RTO.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import statistics
from pathlib import Path

HEADER = [
    "run", "case", "expected", "catalog_only",
    "verified_restore", "restore_verification_ms",
]
SCENARIOS = {"valid": "accept", "wrong-data": "reject", "truncated": "reject", "missing": "reject"}
VERDICTS = {"accept", "reject"}


def validate(text: str) -> tuple[list[list[str]], dict[str, object]]:
    lines = text.splitlines()
    image_id = None
    if lines and lines[0].startswith("image_id,"):
        image_id = lines.pop(0).split(",", 1)[1]
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", image_id):
            raise ValueError("Invalid image identifier")
    reader = csv.reader(io.StringIO("\n".join(lines)), strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("Unexpected recovery result header")
    rows: list[list[str]] = []
    seen: set[tuple[str, str]] = set()
    catalog_correct = restore_correct = invalid_catalog = invalid_restore = 0
    durations: list[int] = []
    for row in reader:
        if len(row) != len(HEADER):
            raise ValueError("Unexpected row length")
        run, case, expected, catalog, restored, elapsed = row
        if run not in {"1", "2", "3"} or case not in SCENARIOS:
            raise ValueError("Unexpected run or case")
        if (run, case) in seen:
            raise ValueError("Duplicate recovery case")
        seen.add((run, case))
        if expected != SCENARIOS[case] or catalog not in VERDICTS or restored not in VERDICTS:
            raise ValueError("Invalid verdict or expectation")
        if restored != expected:
            raise ValueError("Restore verification failed its expected verdict")
        if case == "missing":
            if elapsed or catalog != "reject":
                raise ValueError("Invalid missing-archive result")
        elif not re.fullmatch(r"[0-9]+", elapsed):
            raise ValueError("Missing or invalid elapsed time")
        if case == "valid":
            durations.append(int(elapsed))
        catalog_correct += catalog == expected
        restore_correct += restored == expected
        invalid_catalog += expected == "reject" and catalog == "accept"
        invalid_restore += expected == "reject" and restored == "accept"
        rows.append(row)
    if seen != {(run, case) for run in ("1", "2", "3") for case in SCENARIOS}:
        raise ValueError("Incomplete recovery result matrix")
    return rows, {
        "scope": "synthetic PostgreSQL recovery; not production recovery",
        "image_id": image_id,
        "trials": len(rows),
        "catalog_correct": catalog_correct,
        "verified_restore_correct": restore_correct,
        "invalid_catalog_accepted": invalid_catalog,
        "invalid_restore_accepted": invalid_restore,
        "valid_restore_median_ms": statistics.median(durations),
        "valid_restore_min_ms": min(durations),
        "valid_restore_max_ms": max(durations),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--csv-output", type=Path)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()
    try:
        rows, summary = validate(args.input.read_text(encoding="utf-8"))
    except (ValueError, csv.Error, OSError) as exc:
        parser.exit(1, f"Recovery evidence validation failed: {exc}\n")
    if args.csv_output:
        with args.csv_output.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(rows)
    output = json.dumps(summary, indent=2, sort_keys=True) + "\n"
    if args.json_output:
        args.json_output.write_text(output, encoding="utf-8")
    print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
