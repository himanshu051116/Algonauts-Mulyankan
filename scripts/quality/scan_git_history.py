#!/usr/bin/env python3
"""Screen reachable Git blobs for common credential formats; never print matches.

Scope: all refs available in the local clone, unique blobs, UTF-8 text up to 8 MiB.
Does not inspect binary contents, unreachable objects, remote-only refs or arbitrary
secret formats. Run from a full clone for the broadest available coverage.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024
PATTERNS = {
    "AWS access key identifier": re.compile(rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "GitHub token": re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "private key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "AWS signed URL": re.compile(rb"X-Amz-Signature=[a-fA-F0-9]{64}\b"),
    "Supabase secret": re.compile(rb"\bsb_secret_[A-Za-z0-9_-]{20,}\b"),
    "OpenAI-style key": re.compile(rb"\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}\b"),
    "long JWT": re.compile(rb"\beyJ[A-Za-z0-9_-]{40,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\b"),
}


def git(root: Path, *args: str, data: bytes | None = None) -> bytes:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        input=data,
        capture_output=True,
        check=True,
        timeout=120,
    ).stdout


def scan(root: Path) -> tuple[dict[str, object], int]:
    shallow = git(root, "rev-parse", "--is-shallow-repository").strip() == b"true"
    ids = git(root, "rev-list", "--objects", "--all", "--no-object-names").splitlines()
    if not ids:
        raise ValueError("No reachable objects found")
    metadata = git(
        root, "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)",
        data=b"\n".join(ids) + b"\n",
    )
    scanned = binary = oversized = 0
    findings: list[dict[str, str]] = []
    for row in metadata.splitlines():
        fields = row.split()
        if len(fields) != 3:
            raise ValueError("Object metadata incomplete")
        oid, kind, size = fields
        if kind != b"blob":
            continue
        if int(size) > MAX_BYTES:
            oversized += 1
            continue
        blob = git(root, "cat-file", "blob", oid.decode("ascii"))
        if len(blob) != int(size):
            raise ValueError("Object size mismatch")
        if b"\x00" in blob:
            binary += 1
            continue
        try:
            blob.decode("utf-8")
        except UnicodeDecodeError:
            binary += 1
            continue
        scanned += 1
        for label, pattern in PATTERNS.items():
            if pattern.search(blob):
                findings.append({"object": oid.decode("ascii"), "type": label})
    report: dict[str, object] = {
        "scope": "reachable blobs from available local refs",
        "shallow_clone": shallow,
        "text_blobs_scanned": scanned,
        "binary_blobs_skipped": binary,
        "oversize_blobs_skipped": oversized,
        "findings": findings,
    }
    return report, 1 if findings or shallow else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        report, code = scan(args.source.resolve())
    except (OSError, ValueError, subprocess.SubprocessError):
        print("Credential scan could not complete; no credential values are logged.")
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
