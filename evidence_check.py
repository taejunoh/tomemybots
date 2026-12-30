"""Offline review of paired outcomes and interleaved time and memory samples."""
from collections import Counter
import json
import sys

from model_audit import require, token, unique


def fields(row, keys):
    require(isinstance(row, dict) and set(row) == set(keys.split()))


def outcome(row):
    fields(row, "control a b ab ba")
    require(type(row["control"]) is bool)
    a, b = row["a"], row["b"]
    require(all(type(x) is bool or x is None for x in (a, b)))
    first, reverse = row["ab"], row["ba"]
    require(all(x in ("left", "right", "tie", "unknown") for x in (first, reverse)))
    if a is None or b is None:
        return "unknown"
    if not b:
        return "regression" if a else "both_fail"
    if "unknown" in (first, reverse):
        return "unknown"
    if (first, reverse) == ("left", "right"):
        return "regression" if a else "conflict"
    if (first, reverse) == ("right", "left"):
        return "win"
    if first == reverse == "tie" and a:
        return "both_pass"
    return "conflict"


def pairs(data):
    fields(data, "kind baseline candidate models independent blinded matched cases")
    require(data["kind"] in ("skill", "model"))
    require(token(data["baseline"]) != token(data["candidate"]))
    models = data["models"]
    require(isinstance(models, list) and len(models) == 2)
    require((token(models[0]) == token(models[1])) == (data["kind"] == "skill"))
    cases = data["cases"]
    require(isinstance(cases, dict) and cases)
    groups = {"control": Counter(), "task": Counter()}
    for key, case in cases.items():
        token(key)
        verdict = outcome(case)
        groups["control" if case["control"] else "task"][verdict] += 1
    controls, tasks = groups.values()
    counts = controls + tasks
    flags = [data[k] for k in ("independent", "blinded", "matched")]
    require(all(type(v) is bool for v in flags))
    decision = "review"
    if counts["regression"] or counts["both_fail"]:
        decision = "hold"
    elif not all(flags) or counts["unknown"] or counts["conflict"] or not controls or not tasks["win"]:
        decision = "inconclusive"
    return {"decision": decision, **groups}


def abba(data):
    fields(data, "baseline candidate limits_pct noise_pct runs")
    a, b = token(data["baseline"]), token(data["candidate"])
    require(a != b)
    fields(data["limits_pct"], "ms mib")
    noise = data["noise_pct"]
    require(all(type(x) is int and 0 <= x <= 100 for x in [noise, *data["limits_pct"].values()]))
    runs = data["runs"]
    require(isinstance(runs, list) and len(runs) == 4)
    for row, build in zip(runs, [a, b, b, a]):
        fields(row, "build conditions ms mib")
        require(row["build"] == build and token(row["conditions"]) == runs[0]["conditions"])
        require(all(type(row[k]) is int and 0 < row[k] <= 10**12 for k in ("ms", "mib")))
    result = {}
    for key, limit in data["limits_pct"].items():
        x, y, z, w = [r[key] for r in runs]
        noisy = any(abs(i-j)*100 > noise*min(i, j) for i, j in ((x, w), (y, z)))
        regression = (y+z)*100 > (x+w)*(100+limit)
        result[key] = {"change_pct": round(100*(y+z-x-w)/(x+w), 4),
                       "noisy": noisy, "over_limit": regression}
    decision = "review"
    if any(row["over_limit"] and not row["noisy"] for row in result.values()):
        decision = "hold"
    elif any(row["noisy"] for row in result.values()):
        decision = "inconclusive"
    return {"decision": decision, **result}


if __name__ == "__main__":
    try:
        require(len(sys.argv) == 2)
        check = {"--pairs": pairs, "--abba": abba}[sys.argv[1]]
        printout = check(json.load(sys.stdin, object_pairs_hook=unique))
    except (ValueError, KeyError, RecursionError):
        print("Invalid evidence. See docs/EVIDENCE-CHECK.md.", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(printout, indent=2))
    sys.exit(0 if printout["decision"] == "review" else 1)
