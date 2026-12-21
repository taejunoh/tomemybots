"""Offline reconciliation of anonymized observations for one request and revision."""
import json
import re
import sys

METRICS = ("requests", "clicks", "decisions", "resumes", "interruptions", "retries")


def ids(values):
    if not isinstance(values, list) or any(
        not isinstance(v, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", v)
        for v in values
    ):
        raise ValueError
    return set(values)


def summarize(record):
    fields = {"observed", "complete", "required", "accepted", "worker_done"}
    if not isinstance(record, dict) or record.keys() - fields:
        raise ValueError
    observed = record.get("observed", {})
    complete = ids(record.get("complete", []))
    if (not isinstance(observed, dict) or observed.keys() - set(METRICS)
            or not complete <= observed.keys()):
        raise ValueError
    counts = {}
    for key in METRICS:
        count = len(ids(observed.get(key, [])))
        counts[key] = {"observed": count, "total": count if key in complete else None}
    required = ids(record.get("required"))
    accepted = ids(record.get("accepted", []))
    if not required or not accepted <= required:
        raise ValueError
    return {
        "counts": counts,
        "worker_reports": len(ids(record.get("worker_done", []))),
        "outstanding": sorted(required - accepted),
        "ready_for_owner_review": required == accepted,
    }


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


if __name__ == "__main__":
    try:
        report = summarize(json.load(sys.stdin, object_pairs_hook=unique_fields))
    except (ValueError, KeyError, RecursionError):
        sys.exit("Invalid audit input. See docs/RUN-AUDIT.md.")
    print(json.dumps(report, indent=2))
