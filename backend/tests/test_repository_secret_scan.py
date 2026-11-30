from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCAN = Path(__file__).resolve().parents[2] / "scripts" / "quality" / "scan_git_history.py"


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def test_history_scan_detects_deleted_credentials_without_logging_value(tmp_path: Path) -> None:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.email", "fixture@example.invalid")
    _git(tmp_path, "config", "user.name", "Synthetic fixture")
    path = tmp_path / "example.txt"
    marker = "AK" + "IA" + "A" * 16
    path.write_text(marker, encoding="utf-8")
    _git(tmp_path, "add", "example.txt")
    _git(tmp_path, "commit", "-m", "synthetic history fixture")
    _git(tmp_path, "rm", "example.txt")
    _git(tmp_path, "commit", "-m", "remove fixture")
    result = subprocess.run(
        [sys.executable, str(SCAN), "--source", str(tmp_path)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 1
    assert marker not in result.stdout + result.stderr
    report = json.loads(result.stdout)
    assert any(x["type"] == "AWS access key identifier" for x in report["findings"])


def test_history_scan_reports_clean_text_and_binary_exclusions(tmp_path: Path) -> None:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.email", "fixture@example.invalid")
    _git(tmp_path, "config", "user.name", "Synthetic fixture")
    (tmp_path / "example.txt").write_text("ordinary synthetic text", encoding="utf-8")
    (tmp_path / "binary.dat").write_bytes(b"\x00\x01\x02")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-m", "synthetic fixtures")
    result = subprocess.run(
        [sys.executable, str(SCAN), "--source", str(tmp_path)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0
    report = json.loads(result.stdout)
    assert report["text_blobs_scanned"] == 1
    assert report["binary_blobs_skipped"] == 1
    assert report["findings"] == []
