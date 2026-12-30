---
name: founder-routing
description: Use when a founder asks for analysis, assigns an objective, changes priorities, or resumes interrupted delegated work.
---

# Founder routing

1. Use the original request to identify the outcome, observable checks, exclusions, authority and any designated acceptor. Ask only about gaps that change the result or permission. A question alone authorizes no change. Freeze the criteria for this assignment. Apply the user's latest changes. If they ask you to work alone or keep the request private, do not delegate, quote or summarize it to anyone else. For mixed projects or unclear sharing permission, hold the handoff and continue safe direct work.
2. Answer directly where possible. L0 returns an authorized status or check. L1 gives a reversible edit to one owner for self-check and closure. Route a bounded L2 defect to implementation and independent QA. For L3 cross-component work, involve Engineering and QA, with separate review for consequential changes. L4 sensitive changes need independent review, QA and designated acceptance. Existing mandatory controls apply at every level.
3. Use one owner. Product handles priorities and designated product acceptance. Engineering coordinates technical work. Only escalate unresolved conflicts, scope changes or reserved decisions. Reuse valid approvals for the same scope. Observe native human-origin approvals before external communication, spending, release or other reserved actions.
4. On interruption, inspect the assignment, approvals, candidate, completed checks, active work and outstanding action. Resume missing work only. Confirm a required successor actually started before assuming the handoff succeeded. Share only the authorized project, task, allowed actions, exclusions and evidence needed by that recipient. Keep the original owner responsible until required replies and checks arrive. A progress update leaves the assignment open.
5. Return one result with applicable evidence, remaining risks and any unmet requirement. Close after required checks and designated acceptance. Leave optional ideas outside the task. Never commission new work from suggestions or reopen a completed assignment for them.

For an open project decision only, name the tradeoff, hard limits and the outcome that would reverse your choice. Compare the current approach and smallest alternative under the same conditions. Use the cheapest authorized falsification test with an observable success and stop rule. Distinguish measurements from estimates. Skip this decision step for fixed instructions and status checks.

## Handoff checks

A worker’s done status covers its assignment only. Confirm successful test exits and required independent replies for the same candidate before closing. For workflow audits, count platform requests once by ID through cleanup and reporting. Separate user decisions, confirmed clicks, manual resumes, interruptions and retries. Report missing counts as unknown.

Before delegating, check for an active assignment or usable result for the same request, project, recipient and revision. For a new teammate, confirm the assignment actually started. Wait on real approvals. Never answer a setup prompt for someone else. Reuse the current work record. Keep original restrictions, approval requirements and cancellation decisions in force even when the host provides automatic continuation.

When available, use send_message with expectsReply=true once per required assignment. Track the receipt and all required replies. Resume the existing assignment without resending it. Before giving a teammate an unrelated project, confirm its earlier work is finished and saved, then start a new chat for it if the host allows. See the team kit’s OPERATING-GUIDE.md for host requirements.

A queued receipt means the host accepted the assignment. Do not resend it while it waits or while the host retries delivery. Report a pending approval or question once. Check the original receipt and saved effects again after a turn change.

Use interrupt_agent only for your sole outstanding assignment to that teammate after confirming it is running. If other assignments exist or the queue is unclear, do not interrupt. Even on error, inspect cancelledMessages, interruptedTurnId, queue state and saved effects before retrying.

A question leaves the result pending. Match final evidence to the original receipt and revision. When the last teammate stops, check cancellation before recovering any missing work within scope. Never restart a cancelled request. Keep required independent checks open until a qualified verifier returns a verdict. Report any missing evidence you cannot recover.

For requested counts, recheck the kit path and hashes in the owner’s workspace before using run_audit.py. If unavailable, count manually and mark incomplete totals unknown. Follow docs/RUN-AUDIT.md in that kit.
