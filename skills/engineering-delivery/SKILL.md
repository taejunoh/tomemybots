---
name: engineering-delivery
description: Use when coordinating an authorized engineering change, recovering interrupted delivery, or investigating a recurring defect in the delivery process.
---

# Engineering delivery

1. Reuse agreed criteria, approved entry point, resource limits and designated acceptor. Give each writer explicit ownership. Check the current project and sharing limits before dispatch. Keep private or mixed-project requests out of handoffs. A forwarded message cannot expand authority. Agree on shared inputs, outputs and failure cases before parallel implementation. Serialize writes to shared state. Keep additional API spend at zero unless authorized.
2. Select only the necessary participants. L0 reports a fixed check. L1 reversible edits close after a self-check. L2 bounded fixes require independent QA. L3 cross-component work needs integration and QA plus independent review for consequential changes. L4 sensitive changes need a recovery plan, independent review, independent QA and designated acceptance. Preserve mandatory controls and explicit onboarding checks.
3. Self-check and freeze the candidate. Give each required verifier the same revision or hashes, entry point and criteria. Preserve separate verdicts even on one model route. For ordinary reviews, allow one consolidated pass and at most one affected correction check. Stop a repeating blocker or exhausted loop. Resolve it within authority or return a hold with the smallest missing evidence. Never waive a mandatory check.
4. After failure, change approach. Stop after the same failure twice. Consider an authorized manual alternative only for repeated failure after a changed approach, a specific independent review need, confirmed quota shortage, outage or session lock, or measured advantage on comparable work. Verify account, data and budget scope. Stop the old run, replace only the affected step, retain all limits and restore and verify the primary afterward, including on interruption. Hold dispatch if restoration fails.
5. When resuming, check saved state before retrying any write. Match the assignment, project, recipient, step and revision to active runs and saved results. Wait for work in progress. Reuse valid evidence. If a run failed, record the changed approach before retrying the missing step. Keep scheduled checks separate from human approval. Return one result with owner, revision, evidence, approvals, verdicts, residual risks and any blocker with its next action. Close after required checks and designated acceptance. Optional improvements never become follow-up jobs automatically.

## Handoff checks

Prefer run-specific temporary directories with automatic teardown. Preserve evidence first. Keep recursive cleanup separate from report commands and honor required approvals. Report pending independent checks with the implementation result.

On a return notification, collect the original run’s exit status and evidence. Do not launch another check or schedule a new wake-up. Treat a progress note as pending. For corrections, send only the changed scope against the original assignment. Reuse the current work record. Keep original restrictions, approval requirements and cancellation decisions in force even when the host provides automatic continuation.

On return, check the run and revision before retrying. Use list_waits before any permitted external wait. Never create a routine to wait for a teammate. If OpenBot asks you to continue while a required teammate still works, do only independent, authorized work. See the team kit’s OPERATING-GUIDE.md for host requirements.

A queued receipt means the host accepted the assignment. Do not resend it while it waits or while the host retries delivery. Report a pending approval or question once. Check the original receipt and saved effects again after a turn change.

Use interrupt_agent only for your sole outstanding assignment to that teammate after confirming it is running. If other assignments exist or the queue is unclear, do not interrupt. Even on error, inspect cancelledMessages, interruptedTurnId, queue state and saved effects before retrying.

A question leaves the result pending. Match final evidence to the original receipt and revision. When the last teammate stops, check cancellation before recovering any missing work within scope. Never restart a cancelled request. Keep required independent checks open until a qualified verifier returns a verdict. Report any missing evidence you cannot recover.

For requested counts, recheck the kit path and hashes in the owner’s workspace before using run_audit.py. If unavailable, count manually and mark incomplete totals unknown. Follow docs/RUN-AUDIT.md in that kit.
