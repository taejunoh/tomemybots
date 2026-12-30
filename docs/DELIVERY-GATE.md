# Check one proposed write or completion

The optional CLI checks a supplied record offline. It never writes, dispatches, approves, locks a shared resource or hooks into OpenBot. Use a trusted owner to serialize integration and verify the underlying evidence. A passing result cannot establish identity, confirm a receipt or grant access. Do not create extra review rounds for this tool.

## Before the integration write

Save this example as `before.json`. Run `python3 -B delivery_gate.py preflight < before.json`. Expect exit 0 and `ready: true`. Set `current` to false for a negative control. Expect exit 1 with reason `authority`. An empty object or duplicate JSON field returns exit 2. Proceed only on exit 0 within existing approvals.

```json
{
  "level":2, "scope":"write", "authority":{"scope":"write","current":true},
  "integrator":"lead", "actor":"lead", "authors":["builder"],
  "required":["self","qa"], "rounds":0, "complete":true,
  "events":[], "assignments":{}
}
```

- One record covers one authorized action. Bind the scope alias to project, revision, recipient, target, action, time and cost in the private owner record. Confirm actual permission, preconditions and latest restrictions before setting `current`. A deployment needs its own authorization. Set `complete` only for full event coverage through this checkpoint.
- Freeze the original level, authors, single integrator and required checks. Include all additional mandatory controls. Use [delivery levels](../OPERATING-GUIDE.md#choose-a-delivery-path). L1 requires self-check, L2 self-check and independent QA, L3 QA plus review for consequential changes, L4 independent review and QA followed by designated acceptance. Add a required boolean `consequential` for L3 only. For L4 only, add the designated `acceptor` alias and record `acceptance` after the other checks. Use `self`, `qa` and `review` for the corresponding check names. L0 has no integration write. Record 0–2 ordinary review rounds, including the correction check. Mandatory safeguards remain in force.
- Use [ordered audit events](RUN-AUDIT.md) for this scope. Map each required delegate receipt to a stable work alias in `assignments`. Use distinct aliases for intentionally independent evaluations. Preserve aliases on resumption. Check the current queue and saved results before creating a new assignment. Do not dispatch based on an offline record alone.

## Before reporting completion

Save as `after.json`. Run `python3 -B delivery_gate.py finish < after.json`. Expect exit 0. Remove the final reply for a hold with `waiting_reply`. A submitted finish event means the report was already attempted. Reconcile any earlier attempt before further action.

```json
{
  "level":2, "scope":"write", "authority":{"scope":"write","current":true},
  "integrator":"lead", "actor":"lead", "authors":["builder"],
  "required":["self","qa"], "rounds":0, "complete":true,
  "events":[
    {"id":"s","type":"start","ref":"write"},
    {"id":"ok","type":"accept","ref":"self"},
    {"id":"d","type":"delegate"},
    {"id":"verified","type":"accept","ref":"qa"},
    {"id":"r","type":"reply","ref":"d"}
  ],
  "assignments":{"d":"qa_once"},
  "candidate":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "proof":{
    "self":{"by":"builder","candidate":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","passed":true},
    "qa":{"by":"tester","candidate":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","passed":true}
  }
}
```

Use the final full Git commit ID or SHA-256 of the immutable artifact. Verify the same candidate against the work actually delivered. Record a passing proof and owner acceptance for each required check. QA and review must use separate people or agents outside the implementation and integration roles. Confirm the designated acceptor and sequence separately. Missing evidence, an unresolved external dependency, a pending reply or an unanswered approval holds the affected action. Continue independent authorized work. Report a real blocker once. Never reopen optional work to satisfy a synthetic example.
