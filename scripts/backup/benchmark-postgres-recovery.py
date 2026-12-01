#!/usr/bin/env python3
"""Benchmark isolated restores of deterministic PostgreSQL fixtures."""

import argparse
import csv
import hashlib
import json
import os
import platform
import shutil
import statistics
import subprocess
import tempfile
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


PROFILES = {"weekly": (1_000,), "full": (100, 1_000, 10_000)}
REPETITIONS = 3
CRITERIA = 23
MEMORY_LIMIT_MIB = 768
TMPFS_LIMIT_MIB = 384
CPU_LIMIT = 1
CASES = {
    "valid": "accepted",
    "wrong-content": "digest-mismatch",
    "truncated": "restore-error",
    "missing": "missing-archive",
}

SCHEMA = """
CREATE TABLE proposals (
    id integer PRIMARY KEY,
    title text NOT NULL,
    evidence_summary text NOT NULL
);
CREATE TABLE evaluations (
    proposal_id integer NOT NULL REFERENCES proposals(id),
    criterion integer NOT NULL CHECK (criterion BETWEEN 1 AND 23),
    outcome text NOT NULL,
    evidence_excerpt text NOT NULL,
    PRIMARY KEY (proposal_id, criterion)
);
"""

ROW_STREAM = (
    "COPY (SELECT * FROM proposals ORDER BY id) TO STDOUT WITH (FORMAT CSV)",
    "COPY (SELECT * FROM evaluations ORDER BY proposal_id, criterion) TO STDOUT WITH (FORMAT CSV)",
)


def capture(*args):
    return subprocess.check_output(args, text=True, encoding="utf-8").strip()


class PostgresDrill:
    def __init__(self, container):
        self.container = container

    def command(self, *args, interactive=False):
        return ["docker", "exec", *(["-i"] if interactive else []), self.container, *args]

    def psql(self, database, *queries):
        args = ["psql", "-XqAt", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", database]
        for query in queries:
            args.extend(("-c", query))
        return self.command(*args)

    def create(self, database):
        subprocess.run(self.command("createdb", "-U", "postgres", database), check=True)

    def drop(self, database):
        subprocess.run(self.command("dropdb", "-U", "postgres", database), check=True)

    def health(self, database):
        return capture(*self.psql(database, "SELECT 1")) == "1"

    def digest(self, database):
        checksum = hashlib.sha256()
        with subprocess.Popen(self.psql(database, *ROW_STREAM), stdout=subprocess.PIPE) as process:
            for chunk in iter(lambda: process.stdout.read(1024 * 1024), b""):
                checksum.update(chunk)
            if process.wait() != 0:
                raise RuntimeError(f"Failed to export ordered rows from {database}")
        return checksum.hexdigest()

    def counts(self, database):
        result = capture(*self.psql(database, """
            SELECT (SELECT count(*) FROM proposals), (SELECT count(*) FROM evaluations)
        """))
        proposals, outcomes = result.split("|")
        return int(proposals), int(outcomes)

    def dump(self, database, archive):
        with archive.open("wb") as destination:
            subprocess.run(
                self.command("pg_dump", "-U", "postgres", "-Fc", database),
                stdout=destination,
                check=True,
            )

    def cgroup_counters(self):
        fields = capture(*self.command("sh", "-c", """
            if [ -r /sys/fs/cgroup/cpu.stat ]; then
                awk '$1 == "usage_usec" { print "cpu_us=" $2 }' /sys/fs/cgroup/cpu.stat
            fi
            if [ -r /sys/fs/cgroup/memory.peak ]; then
                printf 'peak_bytes='
                cat /sys/fs/cgroup/memory.peak
            fi
        """))
        return {key: int(value) for key, value in (line.split("=") for line in fields.splitlines())}


@contextmanager
def isolated_postgres(image_id):
    name = f"mulyankan-recovery-scale-{uuid.uuid4().hex[:12]}"
    subprocess.run(
        [
            "docker", "run", "--detach", "--pull=never", "--name", name,
            "--network", "none", "--cgroupns", "private", "--memory", f"{MEMORY_LIMIT_MIB}m",
            "--memory-swap", f"{MEMORY_LIMIT_MIB}m", "--cpus", str(CPU_LIMIT), "--pids-limit", "100",
            "--tmpfs", f"/var/lib/postgresql/data:rw,size={TMPFS_LIMIT_MIB}m",
            "-e", "POSTGRES_HOST_AUTH_METHOD=trust", "-e", "POSTGRES_INITDB_ARGS=--locale=C",
            image_id, "-c", "listen_addresses=",
        ],
        stdout=subprocess.DEVNULL,
        check=True,
    )
    try:
        drill = PostgresDrill(name)
        for _ in range(60):
            ready = subprocess.run(
                drill.command("pg_isready", "-q", "-U", "postgres"),
                check=False,
            )
            if ready.returncode == 0:
                try:
                    if drill.health("postgres"):
                        break
                except subprocess.CalledProcessError:
                    pass
            time.sleep(1)
        else:
            subprocess.run(["docker", "logs", name], check=False)
            raise RuntimeError("The isolated PostgreSQL instance did not become usable")
        yield drill
    finally:
        subprocess.run(["docker", "rm", "--force", "--volumes", name], check=True,
                       stdout=subprocess.DEVNULL)


def seed_archives(drill, directory, size):
    # The bounded integer size comes from PROFILES. Deterministic, distinct
    # evidence per row keeps this from exercising only highly repetitive data.
    source = "synthetic_source"
    drill.create(source)
    capture(*drill.psql(source, SCHEMA, f"""
        INSERT INTO proposals
        SELECT i, 'Synthetic proposal ' || i,
               (SELECT string_agg(md5(i || ':' || j), '' ORDER BY j)
                FROM generate_series(1, 16) AS chunks(j))
        FROM generate_series(1, {size}) AS ids(i);
        INSERT INTO evaluations
        SELECT p.id, c, CASE WHEN (p.id + c) % 3 = 0 THEN 'abstain' ELSE 'advisory' END,
               (SELECT string_agg(md5(p.id || ':' || c || ':' || j), '' ORDER BY j)
                FROM generate_series(1, 4) AS chunks(j))
        FROM proposals p CROSS JOIN generate_series(1, {CRITERIA}) AS rubric(c);
    """))
    expected_counts = (size, size * CRITERIA)
    if drill.counts(source) != expected_counts:
        raise RuntimeError(f"Fixture row counts did not match {expected_counts}")
    expected_digest = drill.digest(source)
    database_bytes = int(capture(*drill.psql(source, "SELECT pg_database_size(current_database())")))
    valid = directory / "valid.dump"
    drill.dump(source, valid)
    # Change one row near the end of the stream. Both counts still match.
    capture(*drill.psql(source, f"""
        UPDATE evaluations SET evidence_excerpt = repeat('z', 128)
        WHERE proposal_id = {size} AND criterion = {CRITERIA};
    """))
    drill.dump(source, directory / "wrong-content.dump")
    drill.drop(source)
    truncated = directory / "truncated.dump"
    shutil.copyfile(valid, truncated)
    with truncated.open("r+b") as damaged:
        damaged.truncate(valid.stat().st_size // 2)
    return expected_digest, expected_counts, database_bytes


def elapsed_ms(start):
    return round((time.perf_counter_ns() - start) / 1_000_000, 3)


def run_case(drill, archive, expected_digest):
    row = {
        "archive_bytes": archive.stat().st_size if archive.exists() else None,
        "catalog_accepts": False,
        "restore_ms": None,
        "verification_ms": None,
        "restore_and_verification_ms": None,
        "container_cpu_ms": None,
        "restored_proposals": None,
        "restored_outcomes": None,
        "restored_sha256": None,
        "result": "missing-archive",
    }
    if row["archive_bytes"] is None:
        return row

    command = drill.command("pg_restore", interactive=True)
    with archive.open("rb") as content:
        catalog = subprocess.run(
            [*command, "--list"], stdin=content, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
            check=False,
        )
    if catalog.returncode not in (0, 1):
        raise RuntimeError(f"Unexpected catalogue check exit {catalog.returncode}")
    row["catalog_accepts"] = catalog.returncode == 0

    target = "synthetic_restore"
    drill.create(target)
    try:
        cpu_before = drill.cgroup_counters().get("cpu_us")
        started = time.perf_counter_ns()
        with archive.open("rb") as content:
            restored = subprocess.run(
                [*command, "--exit-on-error", "-U", "postgres", "-d", target],
                stdin=content, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=False,
            )
        row["restore_ms"] = elapsed_ms(started)
        if restored.returncode == 0:
            verification_started = time.perf_counter_ns()
            proposals, outcomes = drill.counts(target)
            digest = drill.digest(target)
            row.update(restored_proposals=proposals, restored_outcomes=outcomes,
                       restored_sha256=digest, verification_ms=elapsed_ms(verification_started))
            row["result"] = "accepted" if digest == expected_digest else "digest-mismatch"
        elif restored.returncode == 1 and drill.health(target):
            row["result"] = "restore-error"
        else:
            raise RuntimeError(
                f"Restore infrastructure failed with exit {restored.returncode}: "
                + restored.stderr.decode("utf-8", errors="replace")
            )
        row["restore_and_verification_ms"] = elapsed_ms(started)
        cpu_after = drill.cgroup_counters().get("cpu_us")
        if cpu_before is not None and cpu_after is not None:
            row["container_cpu_ms"] = (cpu_after - cpu_before) / 1_000
        return row
    finally:
        drill.drop(target)


def stats(rows, key):
    values = [row[key] for row in rows if row[key] is not None]
    return {"min": min(values), "median": statistics.median(values), "max": max(values)} if values else None


def run_size(image_id, size, write_row):
    with tempfile.TemporaryDirectory(prefix="mulyankan-recovery-") as temp, isolated_postgres(image_id) as drill:
        directory = Path(temp)
        expected_digest, expected_counts, database_bytes = seed_archives(drill, directory, size)
        rows = []
        for trial in range(1, REPETITIONS + 1):
            for scenario, expected in CASES.items():
                result = run_case(drill, directory / f"{scenario}.dump", expected_digest)
                row = {"dataset_proposals": size, "dataset_outcomes": expected_counts[1],
                       "repeat": trial, "case": scenario, "expected": expected, **result}
                write_row(row)
                same_counts = (row["restored_proposals"], row["restored_outcomes"]) == expected_counts
                if row["result"] != expected or (scenario in ("valid", "wrong-content") and not same_counts):
                    raise RuntimeError(f"Unexpected verdict or row counts for {size} / {trial} / {scenario}: {row}")
                if scenario in ("valid", "wrong-content") and not row["catalog_accepts"]:
                    raise RuntimeError(f"The intact archive failed its catalogue check: {size} / {trial} / {scenario}")
                rows.append(row)

        valid = [row for row in rows if row["case"] == "valid"]
        bad = [row for row in rows if row["case"] != "valid"]
        return {
            "proposals": size,
            "criterion_outcomes": expected_counts[1],
            "postgres_version": capture(*drill.command("postgres", "--version")),
            "expected_sha256": expected_digest,
            "source_database_bytes": database_bytes,
            "valid_archive_bytes": valid[0]["archive_bytes"],
            "container_peak_memory_bytes": drill.cgroup_counters().get("peak_bytes"),
            "correct_verdicts": len(rows),
            "invalid_inputs_detected": len(bad),
            "invalid_inputs_accepted_by_catalog": sum(row["catalog_accepts"] for row in bad),
            "valid_trial_metrics": {
                key: stats(valid, key) for key in (
                    "restore_ms", "verification_ms", "restore_and_verification_ms", "container_cpu_ms"
                )
            },
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="full")
    parser.add_argument("--image", default="postgres:16-alpine", help="Locally available PostgreSQL 16 image")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    image_id = capture("docker", "image", "inspect", "--format", "{{.Id}}", args.image)
    summary = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "profile": args.profile,
        "commit": capture("git", "rev-parse", "HEAD"),
        "github_run_id": os.getenv("GITHUB_RUN_ID"),
        "docker_server_version": capture("docker", "version", "--format", "{{.Server.Version}}"),
        "runner_kernel": platform.release(),
        "runner_architecture": platform.machine(),
        "postgres_image_id": image_id,
        "postgres_image_repo_digests": json.loads(
            capture("docker", "image", "inspect", "--format", "{{json .RepoDigests}}", image_id)
        ) or [],
        "cpu_limit": CPU_LIMIT,
        "memory_limit_mib": MEMORY_LIMIT_MIB,
        "postgres_tmpfs_limit_mib": TMPFS_LIMIT_MIB,
        "repeats_per_case": REPETITIONS,
        "datasets": [],
    }
    with (args.output / "trials.csv").open("w", encoding="utf-8", newline="") as raw:
        writer = None

        def write_row(row):
            nonlocal writer
            if writer is None:
                writer = csv.DictWriter(raw, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)
            raw.flush()

        for size in PROFILES[args.profile]:
            dataset = run_size(image_id, size, write_row)
            summary["datasets"].append(dataset)
            print(f"{size:,} proposals: {dataset['correct_verdicts']}/{REPETITIONS * len(CASES)} correct trials",
                  flush=True)
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
