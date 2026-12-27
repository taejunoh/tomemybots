# Check model routing from existing evidence

Use the optional offline helper when you need to verify saved settings or identify a runtime mismatch. It compares a reviewed [planner](../plan.py) output with anonymized observations. It reads one local plan and standard input. It does not query accounts, read host databases, run provider CLIs, install tools, switch models or submit jobs.

## Try a synthetic example

From a verified copy of the kit, use Python 3.11 or later. Use a new temporary folder outside synced storage. The versions below are fictional examples, not provider requirements.

```sh
audit_dir=$(mktemp -d) &&
python3 -B plan.py standard.json scenarios/design-first.json > "$audit_dir/plan.json" &&
python3 -B model_audit.py "$audit_dir/plan.json" <<'JSON'
{
  "profiles": {
    "frontend": {
      "provider": "claude", "model": "claude-opus-5-6", "effort": "high",
      "automatic": false,
      "manual_backup": {"provider": "codex", "model": "gpt-6.3-astra", "effort": "high"}
    }
  },
  "preflight": [
    {"provider": "claude", "model": "claude-opus-5-6", "version": "1.10.0",
     "minimum": "1.9.9", "model_available": true, "subscription": true, "no_additional_spend": true,
     "supported_efforts": ["medium", "high"]}
  ],
  "request": "job-a", "revision": "build-a",
  "calls": [
    {"request": "job-a", "revision": "build-a", "id": "call-a", "role": "frontend",
     "provider": "claude", "model": "claude-opus-5-6", "effort": "high",
     "mode": "primary", "success": true}
  ]
}
JSON
```

Expect one distinct call. Frontend has matching saved, primary preflight and invocation results. Its backup preflight is unknown. The other nine roles have no observed calls. A valid report exits 0 even with mismatches. Invalid input exits 2. Review each status. A report grants no authorization.

## Use existing observations

Only use a ready plan that reflects the accepted policy for this request and revision. Verify the kit, including `plan.py` and `model_audit.py`, against the trusted release. Keep real names, host paths, IDs, logs, credentials and prompts out of the evidence. Use ASCII aliases made of letters, digits, underscores, dots and hyphens, starting with a letter, digit or underscore. Omit unknown data. An empty object reports missing evidence without triggering any calls.

- **Profiles** map stable planner role keys to independently read settings. Supply the provider, exact model ID, effort, automatic switch flag and manual alternate. Use `manual_backup: null` only after confirming the slot is empty. Multiple alternates or unsupported settings need manual review. Do not copy the plan into the observation. A reused agent without a proposed runtime has no primary target to compare.
- **Preflight** accepts one observation per provider and model. Use evidence for the actual CLI, account and execution context that will run the step. Another binary on PATH may have a different catalog. Supply version triples and a verified minimum only when available. Check subscription eligibility and remaining capacity without overage separately. Record the exact account and CLI catalog result as `model_available`. A confirmed `model_not_found` for this route means false even with a valid subscription. Omission leaves availability unknown. Supply a complete list of supported efforts for this exact model, or an empty list for confirmed lack of support. Omit unverified fields. A version comparison alone cannot establish support.
- **Calls** require request and revision aliases at both record and event level. Record only actual, attributable invocations. Command flags, configured defaults and generic benchmark calls cannot establish a role's actual model. Leave unobserved route fields out. Use a distinct anonymous ID per call, unique within the request. Repeated identical records count once. Mixed scopes and conflicting duplicates are rejected. Use `primary`, `manual` or `automatic` for mode. A manual alternate also needs `authorized: true` to match. Automatic switching conflicts with the policy. Confirm return to the primary from a subsequent saved profile or call.
- **Outcomes** are independent. A mismatch takes priority over unknown, and unknown takes priority over match. A matching route can return `success: false`. A successful call does not imply that the owner accepted the work. See [request reconciliation](RUN-AUDIT.md). Use existing observations first. If a dependency is unknown or incompatible, review only that route and continue independent work within scope.
