"""Offline comparison of a reviewed plan, saved profiles and observed model calls."""
import json
import re
import sys
from pathlib import Path

from plan import READY, ROLE_KEYS

ROUTE = {"provider", "model", "effort"}


def require(condition):
    if not condition:
        raise ValueError


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result))
    return result


def subset(obj, keys):
    require(isinstance(obj, dict) and obj.keys() <= keys)


def token(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9._-]{0,127}", value))
    return value


def tri(value):
    require(value is None or type(value) is bool)
    return value


def verdict(checks):
    if False in checks:
        return "mismatch"
    return "unknown" if None in checks else "match"


def compare(expected, actual):
    checks = []
    for key in ROUTE:
        observed = actual.get(key)
        if observed is not None:
            token(observed)
        target = expected.get(key)
        checks.append(observed == target if target and observed else None)
    return checks


def saved(runtime, profile):
    subset(profile, ROUTE | {"automatic", "manual_backup"})
    checks = compare(runtime, profile)
    switch = tri(profile.get("automatic"))
    checks.append(None if switch is None else not switch)
    backup = profile.get("manual_backup")
    expected = runtime.get("manual_backup")
    if backup is not None:
        subset(backup, ROUTE)
        checks.extend(compare(expected or {}, backup))
    # An omitted observation is distinct from a verified empty slot.
    if "manual_backup" not in profile:
        checks.append(None)
    elif (backup is None) != (expected is None):
        checks.append(False)
    return verdict(checks)


def version(value):
    if value is None:
        return None
    require(isinstance(value, str) and re.fullmatch(r"[0-9]{1,9}(\.[0-9]{1,9}){2}", value))
    return tuple(map(int, value.split(".")))


def inventory(rows):
    require(isinstance(rows, list))
    result = {}
    for row in rows:
        subset(row, {"provider", "model", "version", "minimum", "subscription",
                     "no_additional_spend", "supported_efforts", "model_available"})
        key = token(row["provider"]), token(row["model"])
        require(key not in result)
        installed, floor = version(row.get("version")), version(row.get("minimum"))
        efforts = row.get("supported_efforts")
        if efforts is not None:
            require(isinstance(efforts, list))
            efforts = {token(x) for x in efforts}
        result[key] = (installed, floor, efforts, tri(row.get("subscription")),
                       tri(row.get("no_additional_spend")), tri(row.get("model_available")))
    return result


def preflight(routes, route):
    if not route:
        return None
    key = route["provider"], route["model"]
    installed, floor, efforts, subscription, spend, available = routes.get(key, (None,) * 6)
    checks = {
        "version": installed >= floor if installed and floor else None,
        "subscription": subscription,
        "model_available": available,
        "no_additional_spend": spend,
        "effort": route["effort"] in efforts if efforts is not None and route["effort"] else None,
    }
    return {"status": verdict(checks.values()), **checks}


def invocation(runtime, call):
    subset(call, ROUTE | {"request", "revision", "id", "role", "mode", "authorized", "success"})
    mode = call.get("mode")
    require(mode in (None, "primary", "manual", "automatic"))
    authorized = tri(call.get("authorized"))
    target = runtime.get("manual_backup") if mode == "manual" else runtime
    checks = compare(target or {}, call)
    if mode is None:
        # Without a route selection, the call might be a permitted manual switch.
        checks = [None]
    elif mode == "automatic" or (runtime and not target):
        checks.append(False)
    elif mode == "manual":
        checks.append(authorized)
    return {"mode": mode, "route": verdict(checks), "success": tri(call.get("success"))}


def summarize(plan, evidence):
    require(isinstance(plan, dict) and plan["status"] == READY and not plan["blockers"])
    require(plan["policy"]["automatic_fallback"] is False)
    expected = {}
    for action in plan["actions"]:
        if action["kind"] == "agent":
            role = action["key"]
            require(role in ROLE_KEYS and role not in expected)
            runtime = action["runtime"]
            require(isinstance(runtime, dict) or (runtime is None and action["operation"] == "propose-reuse"))
            expected[role] = runtime or {}
    require(set(expected) == set(ROLE_KEYS))
    subset(evidence, {"profiles", "preflight", "request", "revision", "calls"})
    routes = inventory(evidence.get("preflight", []))
    profiles = evidence.get("profiles", {})
    subset(profiles, set(expected))
    roles = {role: {"saved": saved(rt, profiles.get(role, {})),
                    "preflight": preflight(routes, rt),
                    "backup_preflight": preflight(routes, rt.get("manual_backup")),
                    "calls": [], "invocation": "unknown"} for role, rt in expected.items()}
    calls = evidence.get("calls", [])
    require(isinstance(calls, list))
    seen = {}
    for call in calls:
        require(isinstance(call, dict))
        for scope in ("request", "revision"):
            require(token(call[scope]) == token(evidence[scope]))
        role, call_id = call["role"], token(call["id"])
        observation = invocation(expected[role], call)
        if call_id in seen:
            require(call == seen[call_id])
            continue
        seen[call_id] = call
        roles[role]["calls"].append(observation)
    for row in roles.values():
        states = {call["route"] for call in row["calls"]}
        if states:
            row["invocation"] = "mismatch" if "mismatch" in states else (
                "unknown" if "unknown" in states else "match")
    return {"roles": roles, "distinct_calls": len(seen)}


if __name__ == "__main__":
    try:
        require(len(sys.argv) == 2)
        plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"), object_pairs_hook=unique)
        report = summarize(plan, json.load(sys.stdin, object_pairs_hook=unique))
    except (ValueError, KeyError, TypeError, OSError, RecursionError):
        print("Invalid model audit input. See docs/MODEL-AUDIT.md.", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(report, indent=2))
