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
