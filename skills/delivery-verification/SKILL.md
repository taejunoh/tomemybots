---
name: delivery-verification
description: Use when self-checking implementation, reviewing a frozen change, or independently exercising behavior before a release verdict.
---

# Delivery verification

1. Use the assigned scope, required controls, exact candidate and normal entry point. Keep synthetic data and test state isolated. The implementer checks the result directly. For an L1 copy edit, inspect the saved output or screen and finish. Preserve explicit onboarding requirements.
2. When assigned, review the frozen change independently without editing it. QA independently exercises normal behavior, relevant failures and recovery on the same candidate. Keep distinct verdicts. A reviewer who fixes the artifact must yield independent judgment to a separate qualified owner.
3. Check the observed result and relevant commands, assertions, discovery counts and skips. A successful exit can conceal zero tests. Use a known-failing control when necessary. Report unexecuted checks explicitly. Identify the owner of each check. For a running job, send a pending update with its reference. Verify the exit status and output before returning a verdict. Reuse that evidence on the same candidate while preserving required independent checks.
4. Block only for a failed agreed criterion, absent required evidence or a specific material risk. Cite evidence, consequence, affected action and the minimum resolution. Group blockers in one pass. Optional improvements cannot delay closure. A nonblocking risk can be reported without commissioning work.
5. Return the candidate, evidence and verdict. A clean review ends immediately. For ordinary corrections, recheck only affected findings and behavior on the corrected version once. If the blocker recurs or the budget is exhausted, return the unresolved condition to the owner. Keep mandatory controls intact. No additional review simply because a model changed.

## Handoff checks

Confirm the original test process exited successfully before passing it. Distinguish independent checks from replayed evidence. When auditing approvals, include cleanup and reporting prompts and never infer clicks from requests.

When a required reply is pending, keep the handoff open. Match the final reply to the exact candidate and original run before accepting. A timer, status update or upload alone cannot establish completion. Reuse the current work record. Keep original restrictions, approval requirements and cancellation decisions in force even when the host provides automatic continuation.

Tie evidence to the tested revision. For an explicit final send_message reply, set replyToMessageId to the original ID and expectsReply=false. Avoid a second reply if the host returns the result automatically. See the team kit’s OPERATING-GUIDE.md for host requirements.
