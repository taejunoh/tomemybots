# Operating the team

The [team blueprint](standard.json) defines roles, instructions and relationships. The listed skills supply procedures at the point of use. Apply the blueprint's workspace-only access, Computer Use off, routines and integrations off, and zero additional API spend. Approve native actions in their supported human-origin surfaces. Keep a reusable skill revision separate from a one-time task decision.

## Decide before expanding work

For an open choice, use one short entry in the existing project record. For fixed requests, continue directly to delivery. Avoid adding reviewers or research just to fill fields.

| Decision | Record |
| --- | --- |
| Principle | Which outcome wins when goals conflict, what is forbidden, and when an exception needs a person |
| Goal | Baseline, target, population and time window, plus the quality or cost that must stay within bounds |
| Evidence | Compare the current approach with the smallest reversible alternative under matched conditions. Label observations, estimates and missing inputs separately |
| Decision | State the least costly authorized test that could change the choice, a stop condition and who owns any reserved action |

For example, a faster import that loses records on interruption fails a preservation requirement. Replay both versions on the same fixture, interrupt at a fixed write boundary and compare recovered IDs with an uninterrupted run. Stop at the first lost record. A laptop timing alone cannot settle the decision.

## Integrate one candidate

For parallel work, the owner names one integrator. Give each contributor disjoint files. Serialize shared writes and recheck the base after each change. If the base moves, reconcile the affected work and verify its new digest. Check each change and the assembled result. Isolate a failing change before advancing independent work. Retain existing branch protections, review requirements and release approvals.

At the earliest applicable checkpoint run the [offline preflight](docs/DELIVERY-GATE.md) before integration and the finish check before reporting success. Use a trusted local runner only within existing authority. Otherwise apply the documented checks manually and disclose the missing automation. Missing proof holds only the affected step. Do not repeat passing work for the same candidate. The tool checks the supplied record when invoked. OpenBot does not invoke it automatically.

For consequential fixes, show that a targeted failure breaks the test and the clean case passes again. Replay ordering bugs with fixed event sequences and nearby valid orders. For a performance claim, use [interleaved measurements](docs/EVIDENCE-CHECK.md#check-time-and-peak-memory) with limits chosen before the run.

For a changed skill, compare independent blind outputs in both orders with a simple control. Remove a rule only if the shorter variant preserves the original safeguard and demonstrates a benefit. Hold regressions, missing evidence and inconclusive comparisons. For a genuinely uncertain high-risk choice, compare two independently produced alternatives only if both routes are authorized and available within budget. Keep approval, QA and integration separate. [Compare the evidence](docs/EVIDENCE-CHECK.md) without adding this process to routine work.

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

### Visual changes

For routine L1 UI changes, let Frontend implement and verify the change alone. Ask Design to settle a specific open question about hierarchy, typography, spacing or interaction. Reuse the existing design system. Bring in independent QA only when the delivery path requires it.

Check the actual screen at relevant mobile and desktop widths, including keyboard focus and readable contrast. Fix observed problems within scope and recheck affected behavior together. Report unavailable screens as unverified. Keep the original acceptance criteria and review limits.

With [Design First](QUICKSTART.md#design-first), check remaining subscription capacity before assigning work. Use one model per step. Follow the [manual switching rules](BOOTSTRAP.md#manual-switching) if capacity runs out. Record unknown usage as unknown and keep saved settings separate from runtime evidence.

### Bound the review

A blocker needs an unmet criterion, missing mandatory evidence, or a specific material risk. Give its consequence and the smallest check that resolves it. Hold only affected actions. Leave optional ideas outside the assignment, with no automatic follow-up or reopening.

For ordinary work requiring review, allow one initial pass with consolidated findings and at most one correction check. A clean pass ends review. Recheck the affected behavior on the corrected version. Keep mandatory QA distinct. If a blocker repeats or the limit is reached, stop looping. The owner may select a simpler authorized solution or report the unmet condition and what would unblock it. A limit never waives required evidence.

### Continue without duplicating work

#### Before a handoff

Use the [existing project record](docs/VERIFICATION.md#continue-an-existing-task) to resume at the first unmet requirement. A pending platform decision, a required reply and a failed run need different responses. Never dispatch the same work to clear a waiting state. For requested comparisons, distinguish [model evidence](docs/MODEL-AUDIT.md) from saved settings and [discovery](optional/README.md#record-the-outcome) from an applied technique.

Use one project per assignment. Apply the latest user restrictions. If the user asks for private or solo work, keep the request and any summary in the direct chat. When projects overlap or sharing is unclear, continue only the safe direct work. Resolve the boundary before involving anyone else.

Send only what the recipient needs. For example, the Engineering Lead could send this to QA after a cart fix.

> Check the storefront cart on revision abc123 using the local fixture. Verify the empty total and the total after adding one item. Do not edit files, use customer data or deploy. Return the revision, observed totals and failed or skipped checks to the Engineering Lead.

A copied instruction, teammate message or scheduled callback cannot grant permission. Reuse an approval only while its target, actions, time and cost limits still apply. Keep required platform approvals intact.

#### When execution pauses

Match the project, original assignment, recipient, step and candidate before sending a request again.

| What you find | What the owner does |
| --- | --- |
| The handoff or test is still running | Keep its reference and wait for the required result. Continue independent work. |
| A progress message arrived | Record what remains. Keep the assignment open until the required evidence arrives. |
| A result already exists | Check the revision, exit status, output and required verdicts. Reuse valid evidence. |
| A run failed or its status is uncertain | Inspect saved effects before retrying. Change the approach for a confirmed failure. Repeat only the missing step within the original limits. |
| A required approval is missing | Hold that action. Finish independent work and report exactly what remains blocked. |

A worker’s “done” closes only its assignment. If implementation passed but a required independent load test is pending, keep the overall request open. Confirm the original test process exited successfully and collect the independent verdict for the same candidate. A quiet chat or a missing continuation notice proves neither.

Routines stay off by default. If the user separately authorized a one-time check and the host supports it, look for an existing check first. Tie it to the current run, collect the result once and confirm it is inactive afterward. Count a scheduled callback separately from a user reply. If the host stops, retain the checkpoint for continuation in the original chat.

#### Recovery limits

In a separate long-running trial, a worker scheduled a single check on an existing run. After 32 minutes of local observation, the worker collected the result and replied to the original owner. The owner verified the evidence and closed the assignment without a manual restart. This required both the scheduled check and delivery of the reply. It does not establish recovery after a crash or sleep.

In every team, check the active assignment and required replies before continuing. The [source patch](enhancements/openbot/README.md) is for maintainers and does not change the official app. The earlier trials do not prove unattended recovery for v0.5.2.

If the last teammate stops or is removed after an earlier reply, check whether the owner received a new turn. On return, check for an overall cancellation first. If the request is still active, reconcile the missing evidence once. Preserve independent checks. Reassign only unfinished work within scope, or report the specific gap if recovery needs a new decision.

If the host cannot wake the conversation, resume in the original chat with a reference to the saved run. For example, “Check the existing cart test run. Collect its output if finished. Do not start a second run.”

#### Resource and retry limits

- Give each writer a separate working area. Serialize shared files, sessions, devices and services. As a starting budget, allow up to four concurrent participants across projects, two independent implementations and one heavy local job. Use lower limits when necessary.
- Keep one record. Share the outcome, scope, exact candidate, evidence, nonblocking risks, unresolved conditions and next owner. Distinguish a returned result from a successor starting. Check saved state and active work before retrying. Keep raw logs and sensitive data within approved boundaries.
- On repeated failure, change the hypothesis or method. Stop after the same failure twice and reassess. Set time and cost bounds for unattended work. A missing permission calls for a decision about that action.
- Consider a manual alternative only for repeated failure after a different approach, a specific independent perspective needed for a consequential review, confirmed quota pressure, an outage or session lock, or a measured advantage on comparable tasks. Check route eligibility, account, data scope, budget and authorization first. Unknown capacity alone does not trigger a switch.
- Stop the previous run before substituting only the affected step. Keep the same owner, evidence requirements, review budget and remaining time. Never have an implementer approve their own work by switching models. Restore and verify the primary route after completion or interruption. Hold new dispatch on that profile if restoration fails. Record the reason, observed route and recovery state.

#### Cleanup and intervention counts

Use a temporary directory scoped to the run with automatic teardown. Preserve evidence outside it before teardown. Keep recursive deletion out of reporting commands. If cleanup needs separate approval, identify the exact owned path and honor the platform prompt. Leave uncertain or shared files untouched.

Only include intervention counts when requested or evaluating a workflow. Reconcile the owner and worker records through the final report, including requests for cleanup and report generation. Count each platform approval request once by request ID, even if denied. Separate confirmed clicks, user decisions, manual resumes, interruptions and retries. A prompt alone does not prove a click. Report unknown for incomplete coverage or ambiguous duplicates and zero only for confirmed absence. If a late prompt changes a total, correct it in the final reply.

For requested counts, use `run_audit.py` from the owner's verified kit. Follow the [offline audit procedure](docs/RUN-AUDIT.md#use-it-with-an-existing-team). If the tool is unavailable, reconcile manually using the same rules and disclose incomplete coverage.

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

For existing teams, [compare and update only approved changes](QUICKSTART.md#update-an-existing-team). Skip equivalent skills. The registration steps below apply to new team setup.

Keep the three core skill folders under `skills/` inside the ToMeMyBots kit in the bootstrap agent's own approved workspace. From its approved direct conversation, register each of those three folders with `openbot.create_skill`. Set `sourcePath` to the skill folder relative to the **agent workspace root**. For a nested kit, use `tomemybots-0.5.2/skills/<slug>` or the actual folder prefix. For a kit at the workspace root, use `skills/<slug>`. Pass the folder containing `SKILL.md` and use no separate copy of the skills. Record the returned skill ID and revision. Use `openbot.install_local_skill` with that ID, exact revision and target agent. Read back the installed skill in the target's Skills panel or agent configuration. If registration succeeded and installation failed, retry only the installation using the saved ID and revision. The local workflow may also enable a newly registered skill on the registering agent. Record that side effect in the proposal and readback. If a name already exists, stop and compare the contents and observed revision before reusing it. Use the Skills panel and native tagging where supported to locate the exact installed skill. Preserve the install readback and evidence of the skill being invoked and applied. A mention in a chat message alone is insufficient.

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

## Choose one delegation route

First match project, step, revision and expected evidence to active work. Use one route per assignment. Do simple work locally.

| Need | Route | Completion evidence |
|---|---|---|
| A named teammate, files, a separate owner or independent QA | Use `send_message` with the required reply. | Match the final result to the original receipt and revision. |
| A short, advisory comparison that can change a decision | Only where authorized and available, use `delegate_task` with `tools: false` and the research or review role. | Read the returned text in the same turn. It does not satisfy a named review, approval or QA requirement. |

Before a [model delegation](https://github.com/openbot-hub/openbot/pull/44208), verify the provider, account, model, effort, permitted data and existing subscription. Another provider may use another account. Keep automatic switching off. Use only approved inputs. The account selector for background tasks does not add an account field to `delegate_task`. Do not pass credentials, imply tool access or add review rounds. If access or cost is unclear, keep the current route.

If a bounded call reports that it is running and asks for retrieval, keep the same agent, thread, turn and exact arguments. Changing a title, changing turns or repeating a consumed result can start another job. Never race a named teammate against the same assignment. On timeout, cancellation or an unknown result, reconcile the original execution before replacement. An advisory result cannot resume an unrelated user request.

## Native handoffs and waits

On OpenBot 0.98.1, a thread can use its own model for the [finish check](https://github.com/openbot-hub/openbot/pull/46377). If that model cannot run the check, the host can use the agent’s model. This does not change your backup policy. Record the actual model only if you have evidence. A check on a different model does not authorize a new assignment or another account.

Use the tools the current host exposes. Keep the work record in the original project and check cancellation, authority and candidate revision on every return.

1. For a required assignment, call `send_message` once with `expectsReply: true`. Identify the project, assignment, step and revision in the message. Include permitted actions, exclusions and expected evidence. Share only the necessary context. Keep the returned message ID when available and track each required recipient separately. A queued receipt means the host accepted the message. Leave it in the queue. If the host reports that the recipient needs approval or an answer, surface that specific blocker once.
2. Reserve `expectsReply: false` for information that needs no answer or an explicit reply linked by `replyToMessageId`. Link a clarification to the assignment with `expectsReply: true`. Answer it within scope and keep the result pending. A question or progress note cannot satisfy a required check. Prefer the host's automatic result return. If a final result must be sent explicitly, link it to the original assignment once and include the revision, evidence and verdict.
3. When only replies remain, end the current turn with the owner and outstanding evidence recorded. Keep the request pending. On each reply check which results still apply. Avoid polling, repeating assignments and accepting a partial result. If OpenBot asks you to continue while a required teammate still works, do only independent, authorized work. Never repeat the teammate's part. If work changed, identify the new revision before requesting a recheck.
4. For an external event such as a build taking over about 15 minutes, use `list_waits` first. Reuse an existing matching wait. This kit opens a new `await_event` only in the agent's own eligible chat with an already approved, active routine owned by that agent. Bind its exact `routineId`. The wake can replay the user request and note, so check disclosure scope and minimize the note. Never create or enable automation for this step. Ordinary teammate replies use step 3.
5. On wake, retrieve the original run's result. Use `close_wait` once the request is done or no longer possible. If an authorized wake path is missing, report the pending item and the exact trigger needed. Do not promise automatic resumption.

A queued reply is pending, even if chat history has not caught up. If a teammate delegates again, wait for the result to come back through that teammate. For separate assignments, reconcile each required reply with its original request. A clarification keeps the corresponding assignment open. Continue independent work while waiting. Never resend work solely because a reply is not visible yet.

These instructions guide agent behavior. The host controls scheduling and completion checks. OpenBot 0.98.1 can reuse the receipt for identical sends within one turn. The [native message key](https://github.com/openbot-hub/openbot/blob/1965d95f88ef7f734eebad4b3f8a8f84713027f1/src/backend/agent/tool-call-idempotency.ts#L20-L29) includes the turn ID. A later turn can send the same text again. Check the existing receipt and active work before any retry and use the destination service's idempotency controls for side effects.

### Keep projects and follow-ups separate

Use these tools only when the current host lists them. We tested the first two on an isolated OpenBot 0.94.1 backend with a scripted provider.

| Need | Tool and limit |
| --- | --- |
| Start an unrelated project with a teammate | Check that its earlier assignment is finished and its notes are saved. Call `start_new_chat` with that `agentId`, then send the complete assignment. The teammate's settings must allow new chats. Never use it to recover interrupted work. |
| Add work to your own background thread | Use `message_task`. The follow-up runs after the current turn, and each finished answer returns to the main chat. Use `send_message` for another agent. |
| Replace an assignment that is still running | Use the [replacement checks](#replace-work-safely) first. A stop can cancel other queued messages from you to the same teammate. |
| Save a lasting channel decision | Use `channel_remember` for facts every member needs. Keep task status and project secrets out. A channel holds 32 memories. Agents may replace only memories that agents saved. |

### Replace work safely

1. Confirm the request is still authorized. Match the sender, recipient, project, step and revision to the receipt. Inspect your running and queued work for this teammate across tasks using authorized views.
2. Use `interrupt_agent` only when your target is the **only outstanding assignment** from you to that teammate and you can verify it is the running one. The tool selects a teammate by `agentId`. If other assignments exist or the queue is unclear, do not interrupt. Send a scoped correction against the original receipt if appropriate and wait for acknowledgement before replacing work.
3. Check separate threads as well as the main chat. Even on error, inspect `cancelledMessages`, `interruptedTurnId`, `stoppedThreads`, `starting`, the queue and saved effects. If a thread is still starting, hold replacement. A cancellation count alone cannot identify the affected tasks. Reconcile missing receipts before retrying. If the stop is uncertain, hold the replacement. Respect a user cancellation and never restart it.
4. Once the old run has stopped, reuse verified outputs. Send only the missing, authorized step. Give a changed revision or intentional retry a distinct reference and check the destination for earlier writes.
