"""Offline reconciliation of anonymized observations for one request and revision."""
import json
import re
import sys

METRICS = ("requests", "clicks", "decisions", "resumes", "interruptions", "retries")
EXTRA = ("repeat_approvals", "keep_working", "auto_resumes", "duplicates",
         "premature_finishes", "auto_completions")
DIRECT = {"approval": "requests", "click": "clicks", "decision": "decisions",
          "resume": "resumes", "stop": "interruptions", "retry": "retries",
          "keep_working": "keep_working", "auto_resume": "auto_resumes"}
PLAIN = {"decision", "resume", "auto_resume", "stop", "keep_working", "finish",
         "cancel", "fail"}
LINKED = {"approval", "click", "grant", "deny", "start", "retry", "accept",
          "reply", "question", "followup", "block", "unblock"}


def ids(values):
    if not isinstance(values, list) or any(
        not isinstance(v, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", v)
        for v in values
    ):
        raise ValueError
    return set(values)


def reconcile(events, required):
    """Replay explicit observations in order. No event authorizes another run."""
    if not isinstance(events, list):
        raise ValueError
    counts = {k: set() for k in METRICS + EXTRA}
    seen, approvals, replies = {}, set(), {}
    scopes, started, accepted = set(), set(), set()
    denied = set()
    blocks = set()
    stopped = None
    automatic = finished = False
    for event in events:
        if not isinstance(event, dict):
            raise ValueError
        key, kind, ref = event.get("id"), event.get("type"), event.get("ref")
        ids([key, kind])
        if kind not in PLAIN | LINKED | {"delegate"}:
            raise ValueError
        linked = kind in LINKED or (kind == "delegate" and "ref" in event)
        if event.keys() != ({"id", "type", "ref"} if linked else {"id", "type"}):
            raise ValueError
        if linked:
            ids([ref])
        if key in seen:
            if seen[key] != event:
                raise ValueError
            continue
        if stopped == "cancelled":
            raise ValueError
        seen[key] = event
        if kind in DIRECT:
            counts[DIRECT[kind]].add(key)
        if kind == "approval":
            if ref in scopes:
                counts["repeat_approvals"].add(key)
            scopes.add(ref)
            approvals.add(key)
            finished = False
        elif kind in {"click", "grant", "deny"}:
            if ref not in approvals:
                raise ValueError
            if kind != "click":
                approvals.remove(ref)
            if kind == "deny":
                denied.add(seen[ref]["ref"])
            elif kind == "grant":
                denied.discard(seen[ref]["ref"])
        elif kind == "block":
            blocks.add(key)
            finished = False
        elif kind == "unblock":
            if ref not in blocks:
                raise ValueError
            blocks.remove(ref)
        elif kind == "delegate":
            if linked and ref not in replies:
                raise ValueError
            replies[key] = ref
            finished = False
        elif kind in {"question", "followup", "reply"}:
            if ref not in replies:
                raise ValueError
            if kind == "reply":
                if ref in replies.values():
                    raise ValueError
                del replies[ref]
        elif kind in {"start", "retry"}:
            if kind == "retry" and ref not in started:
                raise ValueError
            if kind == "start" and ref in started:
                counts["duplicates"].add(key)
            started.add(ref)
            finished = False
        elif kind == "accept":
            if ref not in required:
                raise ValueError
            accepted.add(ref)
        elif kind in {"stop", "keep_working", "cancel", "fail"}:
            stopped = {"cancel": "cancelled", "fail": "failed"}.get(kind, "interrupted")
            automatic = finished = False
        elif kind in {"resume", "auto_resume"}:
            stopped = None
            automatic = kind == "auto_resume"
        elif kind == "finish":
            if approvals or replies or blocks or denied or stopped or required != accepted:
                counts["premature_finishes"].add(key)
            elif not finished:
                finished = True
                if automatic:
                    counts["auto_completions"].add(key)
                automatic = False
    state = (stopped if stopped in {"cancelled", "failed"} else
             "denied" if denied else
             "waiting_approval" if approvals else "waiting_reply" if replies else
             "waiting_external" if blocks else
             stopped or ("completed" if finished else
                         "ready_for_review" if required == accepted else "open"))
    return counts, accepted, {"state": state, "pending_approvals": sorted(approvals),
                              "pending_replies": sorted(replies),
                              "pending_blocks": sorted(blocks)}


def summarize(record):
    fields = {"observed", "complete", "required", "accepted", "worker_done", "events"}
    if not isinstance(record, dict) or record.keys() - fields:
        raise ValueError
    required = ids(record.get("required"))
    if not required:
        raise ValueError
    complete = ids(record.get("complete", []))
    details = {}
    if "events" in record:
        if {"observed", "accepted"} & record.keys():
            raise ValueError
        observed, accepted, details = reconcile(record["events"], required)
        metrics = METRICS + EXTRA
        ready = details["state"] in {"ready_for_review", "completed"}
    else:
        observed = record.get("observed", {})
        if not isinstance(observed, dict) or observed.keys() - set(METRICS):
            raise ValueError
        observed = {k: ids(v) for k, v in observed.items()}
        accepted = ids(record.get("accepted", []))
        if not accepted <= required:
            raise ValueError
        metrics = METRICS
        ready = accepted == required
    if not complete <= observed.keys():
        raise ValueError
    counts = {}
    for key in metrics:
        count = len(observed.get(key, []))
        counts[key] = {"observed": count, "total": count if key in complete else None}
    return {
        **details,
        "counts": counts,
        "worker_reports": len(ids(record.get("worker_done", []))),
        "outstanding": sorted(required - accepted),
        "ready_for_owner_review": ready,
    }


def window(records):
    """One anonymized request revision per key, without treating gaps as zeros."""
    if not isinstance(records, dict) or not records:
        raise ValueError
    ids(list(records))
    reports = [summarize(record) for record in records.values()]
    coverage = {}
    for key in METRICS + EXTRA:
        counts = [report["counts"][key] for report in reports if key in report["counts"]]
        known = sum(c["total"] is not None for c in counts)
        observed = sum(c["observed"] for c in counts)
        coverage[key] = {"observed": observed, "complete_records": known,
                         "total": observed if known == len(reports) else None}
    states = {}
    for report in reports:
        state = report.get("state", "unknown")
        states[state] = states.get(state, 0) + 1
    return {"records": len(reports), "states": states, "counts": coverage}


def measured(rows, fields):
    """Aggregate explicit measurements only. Missing, even everywhere, stays unknown."""
    result = {}
    for field in fields:
        values = [row[field] for row in rows if field in row]
        if any(type(v) is not int or v < 0 for v in values):
            raise ValueError
        result[field] = {"known": len(values), "sum": sum(values) if values else None,
                         "total": sum(values) if rows and len(values) == len(rows) else None}
    return result


def sample(records):
    """Five distinct real requests, with optional owner-reviewed outcome evidence."""
    if not isinstance(records, dict) or len(records) != 5:
        raise ValueError
    outcomes = ("seconds", "extra_instructions", "avoidable_approvals",
                "missed_replies", "scope_violations", "delegations",
                "accepted_outputs", "duplicate_assignments", "worker_seconds")
    ui_fields = ("revisions", "tokens", "seconds", "visual_pass", "mobile_pass",
                 "desktop_pass", "accessibility_pass")
    by_model = {}
    audits = {}
    for request, row in records.items():
        if not isinstance(row, dict) or "audit" not in row or row.keys() - set(outcomes) - {"audit", "ui"}:
            raise ValueError
        audits[request] = row["audit"]
        if "ui" in row:
            ui = row["ui"]
            if not isinstance(ui, dict) or "model" not in ui or ui.keys() - set(ui_fields) - {"model"}:
                raise ValueError
            ids([ui["model"]])
            if any(k.endswith("_pass") and ui[k] not in (0, 1) for k in ui):
                raise ValueError
            by_model.setdefault(ui["model"], []).append(ui)
    summary = window(audits)
    summary["outcomes"] = measured(list(records.values()), outcomes)
    for row in records.values():
        if "delegations" in row and any(row.get(k, 0) > row["delegations"]
                                        for k in ("accepted_outputs", "duplicate_assignments")):
            raise ValueError
    summary["ui_by_model"] = {
        model: {"tasks": len(rows), **measured(rows, ui_fields)}
        for model, rows in by_model.items()
    }
    return summary


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


if __name__ == "__main__":
    try:
        if len(sys.argv) > 2:
            raise ValueError
        audit = {"--window": window, "--sample": sample}[sys.argv[1]] if len(sys.argv) == 2 else summarize
        report = audit(json.load(sys.stdin, object_pairs_hook=unique_fields))
    except (ValueError, KeyError, RecursionError):
        sys.exit("Invalid audit input. See docs/RUN-AUDIT.md.")
    print(json.dumps(report, indent=2))
