---
name: engineering-delivery
description: Use when coordinating an authorized engineering change, recovering interrupted delivery, or investigating a recurring defect in the delivery process.
---

# Engineering delivery

1. Reuse agreed criteria, approved entry point, resource limits and designated acceptor. Give each writer explicit ownership. Agree on shared inputs, outputs and failure cases before parallel implementation. Serialize writes to shared state. Keep additional API spend at zero unless authorized.
2. Select only the necessary participants. L0 reports a fixed check. L1 reversible edits close after a self-check. L2 bounded fixes require independent QA. L3 cross-component work needs integration and QA plus independent review for consequential changes. L4 sensitive changes need a recovery plan, independent review, independent QA and designated acceptance. Preserve mandatory controls and explicit onboarding checks.
3. Self-check and freeze the candidate. Give each required verifier the same revision or hashes, entry point and criteria. Preserve separate verdicts even on one model route. For ordinary reviews, allow one consolidated pass and at most one affected correction check. Stop a repeating blocker or exhausted loop. Resolve it within authority or return a hold with the smallest missing evidence. Never waive a mandatory check.
4. After failure, change approach. Stop after the same failure twice. Consider an authorized manual alternative only for repeated failure after a changed approach, a specific independent review need, confirmed quota shortage, outage or session lock, or measured advantage on comparable work. Verify account, data and budget scope. Stop the old run, replace only the affected step, retain all limits and restore and verify the primary afterward, including on interruption. Hold dispatch if restoration fails.
5. When resuming, check saved state before retrying any write. Return one result with owner, revision, evidence, approvals, verdicts, residual risks and any blocker with its next action. Close after required checks and designated acceptance. Optional improvements never become follow-up jobs automatically.
