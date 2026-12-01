from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "recovery_evidence", ROOT / "scripts/quality/validate_recovery_evidence.py"
)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
EVIDENCE = ROOT / "docs/aws-hackathon/evidence"


def test_historical_aws_and_ci_evidence() -> None:
    for name, median in (
        ("recovery-benchmark.csv", 235),
        ("recovery-ci-reproduction.csv", 185),
    ):
        rows, summary = MODULE.validate((EVIDENCE / name).read_text(encoding="utf-8"))
        assert len(rows) == 12
        assert summary["catalog_correct"] == 6
        assert summary["verified_restore_correct"] == 12
        assert summary["invalid_catalog_accepted"] == 6
        assert summary["invalid_restore_accepted"] == 0
        assert summary["valid_restore_median_ms"] == median


@pytest.mark.parametrize("change", ["missing", "duplicate", "wrong_verdict", "wrong_expected", "negative_time"])
def test_reject_invalid_evidence(change: str) -> None:
    lines = (EVIDENCE / "recovery-benchmark.csv").read_text(encoding="utf-8").splitlines()
    if change == "missing":
        lines.pop()
    elif change == "duplicate":
        lines.append(lines[1])
    elif change == "wrong_verdict":
        lines[1] = lines[1].replace(",accept,197", ",reject,197")
    elif change == "wrong_expected":
        lines[1] = lines[1].replace("valid,accept", "valid,reject")
    else:
        lines[1] = lines[1].replace(",197", ",-197")
    with pytest.raises(ValueError):
        MODULE.validate("\n".join(lines))


def test_accept_image_header() -> None:
    original = (EVIDENCE / "recovery-benchmark.csv").read_text(encoding="utf-8")
    image = "sha256:" + "a" * 64
    _, summary = MODULE.validate(f"image_id,{image}\n{original}")
    assert summary["image_id"] == image
