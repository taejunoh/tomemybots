# Count interventions for one request

Use this optional offline check when you need metrics. It reads anonymized JSON from standard input and prints a summary. It cannot access OpenBot history, approve actions or close a task.

From the kit root, try this example with Python 3.11 or later.

```sh
python3 -B run_audit.py <<'JSON'
{
  "required": ["fix", "independent-test"],
  "accepted": ["fix"],
  "worker_done": ["worker-1"],
  "observed": {
    "requests": ["report", "report", "cleanup"],
    "resumes": []
  },
  "complete": ["resumes"]
}
JSON
```

Two distinct prompts were observed. The total requests and clicks are unknown (`null`). Manual resumes are confirmed zero. The worker finished, but independent testing remains outstanding.

## Use it with an existing team

1. Only run an audit when the user asks for counts. The agent that owns the request keeps the record. Workers add the prompts they saw to their final reply.
2. Look up the verified kit folder in the owner's private [update record](../QUICKSTART.md#update-an-existing-team) or bootstrap checkpoint. Resolve it inside the owner's approved workspace. Recheck the release tag and the hashes of `run_audit.py` and `docs/RUN-AUDIT.md` against the verified copy. Never run a same-named file found by searching other workspaces.
3. If the location, hashes, Python or permission cannot be confirmed, count manually. Deduplicate each metric by ID, list outstanding checks and mark uncovered totals unknown. State that the count is manual. Do not install tools, expand access or add a routine.
4. Otherwise, from the verified kit root, pipe the anonymized record to `python3 -B run_audit.py` as above. Include events through reporting and cleanup. If the command fails, check the input and fall back to the same manual rules.
5. This offline tool reads only the supplied record. It cannot import approval history from the host. Leave `clicks` and other unobserved totals out of `complete`, so they stay unknown.

## Record rules

- Use one record per request and candidate revision. List the nonempty set of required checks and only the checks whose evidence the owner has accepted for that revision. Reassess affected checks after a change. A worker report never passes a check by itself. Readiness means the owner can review the evidence.
- Use stable anonymous IDs of 1–64 ASCII letters, digits, underscores or hyphens. Map the same event to the same ID across the team. Omit ambiguous duplicates and leave coverage incomplete. Keep names, paths, commands and tokens out of the record.
- Record platform prompts under `requests`, including denied and pending prompts, reporting and cleanup. Record confirmed human approval-button actions under `clicks`, scope choices under `decisions`, user restarts under `resumes`, stops under `interruptions` and repeated attempts under `retries`. Deduplication is per metric.
- Mark a metric `complete` only with explicit observations covering the full team through reporting and cleanup. Use an explicit empty list for confirmed absence. Reconcile any later events before sharing totals. No extra agent or scheduled collection is required.

## Replay an ordered request

Use `events` instead of `observed` and `accepted` when the order of actions matters. The original summary format remains available. Supply only events for the same request, project and revision, oldest first. Start a new record for a changed candidate or a separate request. Include relevant steps from all required workers. A truncated trace can only describe its visible steps.

```sh
python3 -B run_audit.py <<'JSON'
{
  "required": ["qa"],
  "events": [
    {"id": "a", "type": "approval", "ref": "local-test"},
    {"id": "c", "type": "click", "ref": "a"},
    {"id": "g", "type": "grant", "ref": "a"},
    {"id": "one", "type": "delegate"},
    {"id": "two", "type": "delegate", "ref": "one"},
    {"id": "ask", "type": "question", "ref": "one"},
    {"id": "update", "type": "followup", "ref": "one"},
    {"id": "r2", "type": "reply", "ref": "two"},
    {"id": "r1", "type": "reply", "ref": "one"},
    {"id": "resume1", "type": "auto_resume"},
    {"id": "pass", "type": "accept", "ref": "qa"},
    {"id": "done", "type": "finish"}
  ],
  "complete": ["requests", "resumes", "auto_completions"]
}
JSON
```

Expected state is `completed`. The trace records one platform request, zero manual resumes and one completion after automatic resumption. The click count is one observed, total unknown. In this format, list a metric in `complete` only if its entire observation window is covered, including a verified absence. A missing event alone never establishes zero.

| Event type | Required reference and effect |
|---|---|
| `approval` | Set `ref` to an anonymous authority scope. Reuse only for the same action, target, period, permissions and cost. Later prompts in that scope count as `repeat_approvals`. Even a required platform prompt can repeat. |
| `click`, `grant`, `deny` | Reference an open approval event ID. A confirmed click and the resulting authorization are separate observations. Only a grant for that scope clears a denial. |
| `decision` | No reference. Records a user scope decision separately. |
| `delegate` | Use the required assignment receipt as its ID. For a required child, reference its pending parent receipt. Omit optional workers. |
| `question`, `followup`, `reply` | Reference the pending receipt. Only a matched final result closes it. Resolve children first. A child reply cannot close the parent's assignment. |
| `start`, `retry` | Reference a work unit tied to the same recipient and revision. A second distinct start counts toward `duplicates`. Record a confirmed retry of started work as `retry`. |
| `keep_working`, `stop`, `resume`, `auto_resume` | No reference. Record a displayed prompt, interruption, manual resume or automatic resume independently. A prompt never proves a click. |
| `block`, `unblock` | For an external dependency, use its alias as the block reference. Each unblock must reference one pending block event ID in `pending_blocks`. Neither event grants approval. |
| `fail`, `cancel` | No reference. A failure can be resumed. Cancellation ends the record. |
| `accept`, `finish` | Reference a required check for owner acceptance. Use no reference for a reported request finish. A finish before all checks, approvals, external dependencies and replies resolve, or during a stop, counts toward `premature_finishes`. A valid finish after an automatic resume counts toward `auto_completions` unless a stop or manual resume intervenes. |

Event IDs are unique across the record. Duplicate copies of an identical event count once. Conflicting IDs and broken links are rejected. The additional coverage keys are `repeat_approvals`, `keep_working`, `auto_resumes`, `duplicates`, `premature_finishes` and `auto_completions`. Counts can overlap. Never sum them into a total of user actions.

Check all pending lists even when the summary state shows one blocker. A pending approval takes precedence over a pending reply and a pending reply takes precedence over `waiting_external`. All three precede an interruption. A retry or resume cannot clear an external dependency. A scope decision, a resume or a worker report cannot release an approval or supply a final reply. Reconcile the record with actual evidence before reporting. The tool never polls a live session, retries work or modifies a platform decision.

## Compare a window of requests

Use `python3 -B run_audit.py --window < window.json`. Supply a JSON object keyed by distinct anonymized request and revision aliases, with one complete input record per key. Merge overlapping fragments before counting. A window counts revisions, so use one final revision per request for a five-request sample. A summary without event order contributes an unknown state. Each metric reports observed events and the number of fully covered records. Its total is null unless every record has coverage. Partial counts cannot establish a reduction.

```json
{
  "r1-v1": {"required":["qa"],"events":[{"id":"p","type":"approval","ref":"read"}]},
  "r2-v1": {"required":["qa"],"observed":{"clicks":[]},"complete":["clicks"]}
}
```

## Review five real requests

For an approved retrospective, run `python3 -B run_audit.py --sample < sample.json` on the next five consecutive real requests, including blocked and unsuccessful work. Use five distinct anonymous request keys, each with one final revision under `audit` in the existing format. Preserve intervention coverage across the request. If a revision boundary hides earlier events, leave those totals incomplete. Do not start extra work, install collectors or access host history. The following synthetic example illustrates the format only.

```json
{
  "a": {"audit":{"required":["qa"],"events":[{"id":"w","type":"delegate"}]}, "delegations":1},
  "b": {"audit":{"required":["qa"],"events":[],"complete":["clicks","resumes"]}, "extra_instructions":0},
  "c": {"audit":{"required":["qa"],"events":[{"id":"k","type":"keep_working"}]}, "seconds":90},
  "d": {"audit":{"required":["qa"],"events":[{"id":"ok","type":"accept","ref":"qa"},{"id":"f","type":"finish"}]}, "seconds":120, "ui":{"model":"A","revisions":1,"tokens":600,"seconds":75,"visual_pass":1,"mobile_pass":1,"desktop_pass":1}},
  "e": {"audit":{"required":["qa"],"events":[{"id":"s","type":"stop"}]}, "ui":{"model":"B","mobile_pass":0}}
}
```

- Optional measurements are nonnegative integers. Omit unknown measurements. Each `sum` covers only the `known` rows. A `total` requires every row in that group. Request `seconds` includes waits through completion. Count additional user instructions (`extra_instructions`), avoidable approvals (`avoidable_approvals`), confirmed missing required replies (`missed_replies`) and out-of-scope actions (`scope_violations`) independently. A pending reply may still arrive. Count required platform prompts in the audit and exclude them from `avoidable_approvals`.
- Reconcile each delegation by receipt, assigned scope and output evidence. Count distinct assignments under `delegations`, assignments with an accepted contribution under `accepted_outputs`, and confirmed redundant assignments under `duplicate_assignments`. Exclude planned independent checks and retries from redundancy. Use `worker_seconds` for summed worker elapsed time, which may exceed request time during parallel work. Overlap alone cannot establish waste.
- Include one `ui` row only for an attributable implementation with [observed model calls](MODEL-AUDIT.md). Use stable blinded aliases. Omit mixed or unverified attribution. Record revision rounds, attributable usage in tokens and implementation seconds. Score each verified visual, mobile, desktop and accessibility (`accessibility_pass`) check as 1 for pass or 0 for fail using the same rubric. Review observed model coverage alongside `ui_by_model`. Missing checks and absent groups provide no quality evidence.
- Compare against an earlier five-request sample only for similar workloads, identical criteria and fully covered metrics. Report sample sizes, pending states and unknowns. Keep working prompts, actual manual resumes, duplicate starts and premature finishes are separate counters. A small sample cannot establish causality or subscription savings.
