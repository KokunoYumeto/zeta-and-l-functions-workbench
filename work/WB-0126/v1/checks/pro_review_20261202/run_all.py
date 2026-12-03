#!/usr/bin/env python3
"""Portable offline replay; preserve the archived inputs and outputs.

GPT-6 Astra Pro (OpenAI), 2 December 2026. CC0.
Dependencies: Python 3.10+ and python-flint; tested with python-flint 0.9.0.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def semantic(value):
    """Remove observational/runtime metadata only, retaining all math data."""
    ignored = {"elapsed_seconds", "python", "python_flint", "python_flint_version"}
    if isinstance(value, dict):
        return {k: semantic(v) for k, v in value.items() if k not in ignored}
    if isinstance(value, list):
        return [semantic(v) for v in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        help="New output directory; default is a timestamped sibling of this script")
    args = parser.parse_args()
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    destination = (args.output or HERE / ("replay_" + timestamp)).resolve()
    if destination.exists():
        raise SystemExit("Refusing to overwrite an existing replay directory: " + str(destination))
    import flint
    manifest = HERE / "MANIFEST.sha256"
    checked = 0
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            expected, name = line.split("  ", 1)
            assert sha(HERE / name) == expected, "Archived hash mismatch: " + name
            checked += 1
    destination.mkdir(parents=True)
    records = []

    def execute(directory, filename, archived_output, fresh_output):
        command = [sys.executable, str(directory / filename)]
        started = time.monotonic()
        completed = subprocess.run(command, cwd=directory, text=True, capture_output=True)
        (directory / (Path(filename).stem + ".stdout.txt")).write_text(completed.stdout)
        (directory / (Path(filename).stem + ".stderr.txt")).write_text(completed.stderr)
        record = dict(command=command, exit_code=completed.returncode,
                      wall_seconds=time.monotonic() - started,
                      source_sha256=sha(directory / filename))
        assert completed.returncode == 0, completed.stderr
        archived, fresh = read(archived_output), read(fresh_output)
        assert semantic(archived) == semantic(fresh), "Mathematical result mismatch: " + filename
        record.update(archived_results_sha256=sha(archived_output),
                      fresh_results_sha256=sha(fresh_output), mathematical_data_equal=True)
        records.append(record)
        print(filename + ": PASS", flush=True)

    oracle_directory = destination / "oracle"
    oracle_directory.mkdir()
    shutil.copy2(HERE / "generate_polynomial_oracles.py", oracle_directory)
    execute(oracle_directory, "generate_polynomial_oracles.py", HERE / "polynomial_oracles.json",
            oracle_directory / "polynomial_oracles.json")

    suites = destination / "suites"
    suites.mkdir()
    for filename in ["polynomial_oracles.json", "check_deterministic_local.py", "check_nested_and_degree24.py"]:
        shutil.copy2(HERE / filename, suites / filename)
    flat = suites / "flat_math"
    flat.mkdir()
    shutil.copy2(HERE / "flat_math/check_flat.py", flat / "check_flat.py")
    execute(flat, "check_flat.py", HERE / "flat_math/flat_results.json", flat / "flat_results.json")
    assert read(flat / "flat_fixtures.json") == read(HERE / "flat_math/flat_fixtures.json")
    execute(suites, "check_deterministic_local.py", HERE / "deterministic_local_results.json",
            suites / "deterministic_local_results.json")
    execute(suites, "check_nested_and_degree24.py", HERE / "nested_and_degree24_results.json",
            suites / "nested_and_degree24_results.json")
    result = dict(recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  python=sys.version, python_flint=flint.__version__,
                  manifest_entries_verified=checked,
                  scope="Fresh offline executions; exact mathematical data compared with archived outputs; timing and runtime metadata excluded from equality.",
                  records=records, outcome="PASS")
    (destination / "REPLAY_RECEIPT.json").write_text(json.dumps(result, indent=2) + "\n")
    print("All four programs and every archived mathematical result: PASS")
    print("Fresh outputs: " + str(destination))


if __name__ == "__main__":
    main()
