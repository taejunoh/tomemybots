"""Read-only preflight and finish checks for one authorized integration action."""
import json
import re
import sys

from run_audit import ids, summarize, unique_fields


def fields(obj, keys):
    if not isinstance(obj, dict) or obj.keys() != set(keys.split()):
        raise ValueError


def evaluate(phase, row):
    if phase not in ("preflight", "finish"):
        raise ValueError
    if not isinstance(row, dict) or type(row.get("level")) is not int:
        raise ValueError
    risk_fields = {3: " consequential", 4: " acceptor"}.get(row["level"], "")
    fields(row, "level scope authority integrator actor authors required rounds complete "
                "events assignments" + risk_fields + (" candidate proof" if phase == "finish" else ""))
    auth = row["authority"]
    fields(auth, "scope current")
    ids([row["scope"], auth["scope"], row["actor"], row["integrator"]])
    authors, required = ids(row["authors"]), ids(row["required"])
    level, rounds = row["level"], row["rounds"]
    if (type(level) is not int or not 1 <= level <= 4 or type(rounds) is not int
            or rounds < 0 or not authors or not required or len(required) != len(row["required"])
            or not isinstance(row["assignments"], dict)):
        raise ValueError
    reasons = []
    if auth["scope"] != row["scope"] or auth["current"] is not True:
        reasons.append("authority")
    if row["complete"] is not True:
        reasons.append("coverage")
    if row["actor"] != row["integrator"]:
        reasons.append("integrator")
    minimum = {1: {"self"}, 2: {"self", "qa"}, 3: {"qa"}, 4: {"qa", "review", "acceptance"}}
    if level == 3:
        if type(row["consequential"]) is not bool:
            raise ValueError
        if row["consequential"]:
            minimum[3].add("review")
    if level == 4:
        ids([row["acceptor"]])
    if not minimum[level] <= required:
        reasons.append("criteria")
    if rounds > 2 or (phase == "finish" and "review" in required and not rounds):
        reasons.append("review_rounds")
    events = row["events"]
    audit = summarize({"required": row["required"], "events": events})
    assignments = row["assignments"]
    scopes = ids(list(assignments.values()))
    if (assignments.keys() != {e["id"] for e in events if e["type"] == "delegate"}
            or len(scopes) != len(assignments) or audit["counts"]["duplicates"]["observed"]):
        reasons.append("duplicate_or_untracked")
    if any(e["type"] == "finish" for e in events):
        reasons.append("already_reported")
    if audit["state"] not in ({"open", "ready_for_review"} if phase == "preflight"
                              else {"ready_for_review"}):
        reasons.append(audit["state"])
    if any(e["type"] in {"start", "retry"} and e["ref"] != row["scope"] for e in events):
        reasons.append("outside_scope")
    if level == 4:
        prior = set()
        for event in events:
            if event["type"] == "accept":
                if event["ref"] == "acceptance" and not (required - {"acceptance"}) <= prior:
                    reasons.append("acceptance_order")
                prior.add(event["ref"])
    started = any(e["type"] == "start" and e["ref"] == row["scope"] for e in events)
    if started != (phase == "finish"):
        reasons.append("write_state")
    if phase == "finish":
        candidate = row["candidate"]
        if not isinstance(candidate, str) or not re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", candidate):
            raise ValueError
        proof = row["proof"]
        if not isinstance(proof, dict):
            raise ValueError
        if proof.keys() != required:
            reasons.append("proof_set")
        independent = set()
        for name, item in proof.items():
            fields(item, "by candidate passed")
            by = item["by"]
            ids([by])
            if item["candidate"] != candidate or item["passed"] is not True:
                reasons.append("failed_or_stale")
            if level == 4 and name == "acceptance" and by != row["acceptor"]:
                reasons.append("acceptor")
            if name == "self" and by not in authors:
                reasons.append("self_check")
            if name in {"qa", "review"}:
                if by in authors | independent | {row["integrator"]}:
                    reasons.append("independence")
                independent.add(by)
    return {"ready": not reasons, "reasons": sorted(set(reasons))}


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError
        result = evaluate(sys.argv[1], json.load(sys.stdin, object_pairs_hook=unique_fields))
    except (ValueError, RecursionError):
        print(json.dumps({"ready": False, "reasons": ["invalid_input"]}))
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(0 if result["ready"] else 1)
