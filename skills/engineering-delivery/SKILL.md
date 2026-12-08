---
name: engineering-delivery
description: Use when coordinating an authorized engineering change, recovering interrupted delivery, or investigating a recurring defect in the delivery process.
---

# Engineering delivery

1. Agree on the observable outcome and repository entry point before assigning changes. Record the smallest useful artifact, ownership of files and shared resources, and how the change will be verified. Keep Product responsible for acceptance criteria and Engineering responsible for delivery readiness.
2. Assign an implementer, an independent reviewer and an independent QA verifier. One eligible model route can serve several roles if the owners and their judgments stay separate. Use the smallest approved route that can meet the task and evidence requirements. Keep additional API spend at zero unless explicitly authorized.
3. Ask for self-checks before handoff. Freeze the revision or file hashes for review and QA. Supply the acceptance criteria, evidence entry point and exact artifact to each verifier. Preserve separate verdicts. When a correction changes the artifact, identify affected checks and obtain fresh verdicts against the corrected candidate.
4. Keep a checkpoint with owner, assignment, artifact, approvals, completed checks, open findings and next action. When an update or write may have succeeded, read back the state before retrying. Deliver one terminal result to the originating owner, with each verdict, evidence and remaining limitations.
5. When a defect recurs, reproduce it and distinguish missing context, unclear criteria, defects in the change and weak verification. Fix the narrowest cause. Confirm the new check detects the known failure and accepts the correction. Record the reusable lesson and its evidence. Propose changes to shared policy or skills for explicit approval.
