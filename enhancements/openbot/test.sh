#!/bin/sh
# Run from the patched disposable OpenBot checkout. Keep each shard in its own profile.
set -eu
python3 -B - <<'PY'
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collections import Counter
import json, os
import subprocess

script = "scripts/plan-continuation-e2e.ts"
parts = ["team", *range(1, 9), "voice", "restart"]

def run(part):
    args = ["--team-only"] if part == "team" else [f"--shard={part}/8"]
    path = Path(".openbot-build/plan-continuation-e2e") / ("team.json" if part == "team" else f"report-{part}.json")
    profile = part if part in ("voice", "restart") else "batch"
    if profile != "batch":
        args, path = [], path.with_name(f"isolated-{profile}.json")
    subprocess.run(["bun", script, *args], check=True, env={**os.environ, "TOMEMYBOTS_PROFILE": profile})
    report = json.loads(path.read_text(encoding="utf-8"))
    if not report["passed"] or not report["checks"] or not all(c["passed"] for c in report["checks"]):
        raise SystemExit(f"Empty or failed shard: {part}")
    return report["available"], [c["name"] for c in report["checks"]]

with ThreadPoolExecutor(max_workers=2) as pool:
    reports = list(pool.map(run, parts))
expected = reports[0][0]
actual = [name for _, group in reports for name in group]
if any(names != expected for names, _ in reports) or len(set(expected)) != len(expected):
    raise SystemExit("Inconsistent or duplicate case names")
if Counter(actual) != Counter(expected):
    raise SystemExit("Missing or repeated cases across shards")
print(f"PASS {len(actual)} distinct checks across {len(parts)} nonempty groups")
PY
