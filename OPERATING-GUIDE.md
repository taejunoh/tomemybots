# Operating the Standard team

The [Standard blueprint](standard.json) defines roles, instructions and relationships. The listed skills supply procedures at the point of use. Apply the blueprint's workspace-only access, Computer Use off, routines and integrations off, and zero additional API spend. Approve native actions in their supported human-origin surfaces. Keep a reusable skill revision separate from a one-time task decision.

## Choose a delivery path

Use the original request as the record when it already gives the outcome, owner, observable checks, boundaries and any designated acceptor. Pick the smallest path that covers the risk. The planner proposes setup. These are operating instructions for the team, with no automatic dispatch or enforced limits.

| Level | Example | Work and stopping point |
| --- | --- | --- |
| L0 | Status or a fixed check | Use an existing authorized command or saved result. Report the observed outcome, including failure. Repair only if requested. |
| L1 | Reversible copy edit | One owner checks the saved output or actual screen and closes. Zero separate reviews. |
| L2 | Reproducible defect in one component | Implementer reproduces and self-checks. Independent QA replays the failing and normal paths on the same candidate. |
| L3 | Feature spanning an app and API | Engineering agrees on examples and failure behavior, splits independent writes and integrates one candidate. QA verifies it. Include independent review for consequential changes. |
| L4 | Access control, payments or a data migration | Record risks and recovery before changes. Require separate implementation, independent review and independent QA, then designated acceptance. Deployment needs its own authorization. |

Existing mandatory controls always apply. A one-line permission change belongs at L4. Use Product acceptance when the assignment or policy calls for it. Otherwise the accountable owner returns the result after required checks. Close immediately when those conditions hold. Route cross-project resource conflicts or reserved decisions to the Founder Interface. The Engineering Lead can own a complex delivery without a second management pass.

### Bound the review

A blocker needs an unmet criterion, missing mandatory evidence, or a specific material risk. Give its consequence and the smallest check that resolves it. Hold only affected actions. Leave optional ideas outside the assignment, with no automatic follow-up or reopening.

For ordinary work requiring review, allow one initial pass with consolidated findings and at most one correction check. A clean pass ends review. Recheck the affected behavior on the corrected version. Keep mandatory QA distinct. If a blocker repeats or the limit is reached, stop looping. The owner may select a simpler authorized solution or report the unmet condition and what would unblock it. A limit never waives required evidence.

### Continue without duplicating work

- Give each writer a separate working area. Serialize shared files, sessions, devices and services. As a starting budget, allow up to four concurrent participants across projects, two independent implementations and one heavy local job. Use lower limits when necessary.
- Keep one record. Share the outcome, scope, exact candidate, evidence, nonblocking risks, unresolved conditions and next owner. Distinguish a returned result from a successor starting. Check saved state and active work before retrying. Keep raw logs and sensitive data within approved boundaries.
- On repeated failure, change the hypothesis or method. Stop after the same failure twice and reassess. Set time and cost bounds for unattended work. A missing permission calls for a decision about that action.
- Consider a manual alternative only for repeated failure after a different approach, a specific independent perspective needed for a consequential review, confirmed quota pressure, an outage or session lock, or a measured advantage on comparable tasks. Check route eligibility, account, data scope, budget and authorization first. Unknown capacity alone does not trigger a switch.
- Stop the previous run before substituting only the affected step. Keep the same owner, evidence requirements, review budget and remaining time. Never have an implementer approve their own work by switching models. Restore and verify the primary route after completion or interruption. Hold new dispatch on that profile if restoration fails. Record the reason, observed route and recovery state.

## Conversation and channels

| Surface | Owner and expected result |
| --- | --- |
| Direct Founder Interface conversation | Capture founder intent and reserved decisions. Assign one owner and return the terminal result with an evidence trail. Reuse the bootstrap agent only after an exact identity check and explicit approval. |
| Product | The Product Lead owns prioritization, observable acceptance criteria and product decisions, with Design and Engineering input. The Founder Interface carries unresolved decisions back to the founder. |
| Delivery | The Engineering Lead owns execution and recovery. Each required participant contributes their own evidence. The lead returns the terminal result to the originating owner. |

Use the direct conversation plus Product and Delivery as the initial architecture. Test the return path from Delivery to the Founder Interface and the Product decision before adding any channel.

## Native skills

| Folder | Initial installation and exercise |
| --- | --- |
| [founder-routing](skills/founder-routing/SKILL.md) | Founder Interface. Use during objective intake and recovery of the same assignment. |
| [engineering-delivery](skills/engineering-delivery/SKILL.md) | Engineering Lead. Use during assignment, delivery recovery, handoff and correction. |
| [delivery-verification](skills/delivery-verification/SKILL.md) | Implementer and the separate reviewer and QA agents assigned to the exercise. Verify their distinct use of the same procedure. |

Keep the three core skill folders under `skills/` inside the ToMeMyBots kit in the bootstrap agent's own approved workspace. From its approved direct conversation, register each of those three folders with `openbot.create_skill`. Set `sourcePath` to the skill folder relative to the **agent workspace root**. For a nested kit, use `tomemybots-0.2.1/skills/<slug>` or the actual folder prefix. For a kit at the workspace root, use `skills/<slug>`. Pass the folder containing `SKILL.md` and use no separate copy of the skills. Record the returned skill ID and revision. Use `openbot.install_local_skill` with that ID, exact revision and target agent. Read back the installed skill in the target's Skills panel or agent configuration. If registration succeeded and installation failed, retry only the installation using the saved ID and revision. The local workflow may also enable a newly registered skill on the registering agent. Record that side effect in the proposal and readback. If a name already exists, stop and compare the contents and observed revision before reusing it. Use the Skills panel and native tagging where supported to locate the exact installed skill. Preserve the install readback and evidence of the skill being invoked and applied. A mention in a chat message alone is insufficient.

### Optional discovery

The [RepoFinch guide](optional/README.md) covers a separate, opt-in installation for one agent. Its folder is outside `skills/`. Discovery is never a prerequisite for delivery, onboarding or acceptance. Do not run recommendations, start recurring searches or install candidate repositories as part of discovery.

## Run the acceptance exercise

This onboarding exercise deliberately tests all three skills, independent review, QA and Product acceptance. Those checks are required for this exercise. Use the delivery level above for ordinary assignments.

1. Run `python3 -B -m unittest -v test_plan` from the kit directory and compare the discovered and executed counts. Use the documented plan scenarios as examples for ready-for-review, unknown and conflicting state.
2. On the approved live test server, ask the Founder Interface to deliver a tiny synthetic status tally from a JSON file with duplicate record IDs. Define a rule for duplicates, a representative invalid-input case and a Python standard-library command that exercises the normal entry point. Ask Product to turn those into observable criteria and have Delivery preserve the exact revision or file hashes.
3. Invoke the delivery-verification skill to define checks for this project. Record the command, expected output and exit status for valid input, duplicates and invalid input. Ask the implementer to demonstrate those checks and show that they reject a deliberately wrong result. Ask the reviewer and QA verifier for independent decisions on that same artifact. Have QA rerun the normal entry point and both the normal and failing paths. Record command, exit, test counts, relevant output and skipped checks.
4. Checkpoint the assignment once after delegating, then resume it in the original thread without creating duplicate work. Record the outstanding action and reconcile any missing response from saved state. Have Engineering return a terminal result with evidence to the Founder Interface and Product record its acceptance decision.
5. Verify each skill by its installed revision and use in its task. Capture which people acted, which native approvals appeared, elapsed time, user actions, observed usage and recovery. Keep the exercise and evidence within the disposable workspace. Leave support claims pending for anything the run could not observe.


### Synthetic test contract

Have Product confirm these examples before Delivery begins. Create the CLI and checker inside the approved exercise workspace, outside the read-only starter kit. Use standard-library Python.

| Fixture | JSON input | Expected CLI result |
| --- | --- | --- |
| `unique.json` | `[{"id":"a","status":"open"},{"id":"b","status":"closed"},{"id":"c","status":"closed"}]` | Exit 0, stdout `{"open": 1, "closed": 2}`, empty stderr |
| `conflict.json` | `[{"id":"a","status":"closed"},{"id":"b","status":"open"},{"id":"a","status":"open"}]` | Exit 0, stdout `{"open": 2, "closed": 0}`, empty stderr |
| `invalid.json` | `[{"id":"a"}]` | Exit 1, empty stdout, stderr `record 1: missing status` |
| `invalid-overwritten.json` | `[{"id":"a","status":"open"},{"id":"b"},{"id":"b","status":"closed"}]` | Exit 1, empty stdout, stderr `record 2: missing status` |

Run `python3 -B tally.py <fixture.json>` for each case. Output and diagnostic lines end with a newline. Count each ID once with its last status. Validate every record before counting, including invalid records whose IDs recur later. Supply a wrong first-record-wins expectation for `conflict.json`, including the newline. Verify that the checker exits nonzero only for the expected stdout mismatch, then restore the original expectation and rerun all four cases. Keep the candidate files unchanged throughout the control.
