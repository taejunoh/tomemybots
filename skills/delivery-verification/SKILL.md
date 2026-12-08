---
name: delivery-verification
description: Use when self-checking implementation, reviewing a frozen change, or independently exercising behavior before a release verdict.
---

# Delivery verification

1. Identify the exact candidate, requested behavior and supported entry point. Record the revisions or hashes, commands, fixture and environment. Prefer the project's existing test interfaces. Use synthetic data and segregated state.
2. The implementer runs the relevant tests and normal entry point. The reviewer checks scope, contracts and failure paths against the candidate and cites findings. QA executes acceptance checks independently and captures observed behavior, including relevant recovery. Review and QA each record their own verdict.
3. Read the final result and check discovery counts, skips and expected assertions. An exit code alone is insufficient. Use a known-failing control when a passing runner can hide absent checks. Report checks that were skipped, could not run or failed.
4. Compare verification evidence against the acceptance criteria. Return the candidate, entry points, observed outcomes, decisive evidence and a pass, hold or blocked verdict. Preserve evidence of the initial finding and verify the repaired behavior on the new revision. A written plan or skill mention is insufficient evidence of execution.
