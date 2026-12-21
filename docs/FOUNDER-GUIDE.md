# ToMeMyBots Founder Guide

For an [existing team](../QUICKSTART.md#update-an-existing-team), open a direct chat with your current lead. For a [new team](../QUICKSTART.md#review-approve-and-verify), use your Founder Interface. Describe one outcome you want. For example, “Find out why new volunteers abandon sign-up. Review the current flow and bring me the three biggest problems. Keep this read-only.”

- [The Founder operating model](#the-founder-operating-model)
- [Working with your Founder Interface](#working-with-your-founder-interface)
- [Practical workflows](#practical-workflows)
- [Two projects from request to delivery](#two-projects-from-request-to-delivery)
- [Managing multiple projects](#managing-multiple-projects)
- [Delegation and approval](#delegation-and-approval)
- [Verified delivery](#verified-delivery)
- [Interruptions and recovery](#interruptions-and-recovery)
- [Improving your organization](#improving-your-organization)
- [Founder quick reference](#founder-quick-reference)

## The Founder operating model

**Set the outcome and the stopping point.** As Founder, set the direction, explain what matters to users, and decide which tradeoffs and commitments you can accept. Give the team a way to tell whether the outcome is good enough. Routine decisions about who does the work and how to coordinate it belong with the team.

In the team blueprint, the Founder Interface is your primary contact. It turns your objective into an assignment with one accountable owner, makes sure your constraints travel with the work, and brings you decisions and a consolidated result in your original conversation. A simple question can stay in that conversation.

| Where work happens | Who owns it |
| --- | --- |
| Direct chat | The **Founder Interface** clarifies your intent, records the scope, and brings reserved decisions and results back to you. |
| Product channel | The **Product Lead** owns prioritization, acceptance criteria, and the product acceptance decision. The **Product Designer** helps define user journeys, accessibility, and error and recovery states. |
| Delivery channel | The **Engineering Lead** owns execution, coordination, recovery, and technical readiness. The **Software Architect**, **Frontend Engineer**, **Backend Engineer**, and **Platform Engineer** contribute as needed. |
| Independent checks | The **Independent Reviewer** checks the proposed change against its scope and risks. The **Independent QA** role (quality assurance) tests the same candidate through the way it is normally used. A candidate is the exact saved version being checked. |

When specialists coordinate directly through the team’s working channels, a question about an error state can go from Engineering to Design or Product with the relevant context intact. You can stay focused on decisions such as what the customer should see or which release matters more. When managing several coding agents yourself, you would otherwise have to relay those details, reconcile their answers, and collect the evidence.

The implementer checks their own work first. For consequential work, separate reviewer and QA owners then look for different problems. A reviewer might catch an unintended change to who can edit a record. QA might find that a valid edit fails when tried through the interface. Product uses both verdicts and the observed behavior to decide whether the result meets the agreed user need. The roles can share an eligible model route while keeping their owners and judgments separate. [team blueprint](../standard.json) · [Operating guide](../OPERATING-GUIDE.md)

### How much coordination does this need?

For a label change, ask “Change the button to ‘Save booking’ and check that the full text fits on the phone screen.” One owner can return the observed result and close. A suggestion to redesign the form stays outside the request. For a booking conflict that loses entered data, add independent QA. For a change to who may read bookings, require separate review, QA and the designated acceptance decision.

The [L0–L4 delivery paths](../OPERATING-GUIDE.md#choose-a-delivery-path) scale staffing to the consequences. A general review is optional unless required by that path, your request or existing controls. When required for ordinary work, it has one initial pass and at most one check of corrections. A repeated blocker goes to the owner for a bounded decision. Any unmet mandatory condition stays visible. The team stops when the agreed checks and designated acceptance are complete.

## Working with your Founder Interface

Write as you would to a colleague. “What would it take to let customers download their invoices?” is enough to open a discussion. A more consequential request benefits from an audience, the reason for the work, a precise location, and a few examples of success.

> Our support team sends invoice copies by hand. Assess how subscribers could download their own invoices from the billing page in the customer portal repository. Cover the case where a customer has no invoices and the case where someone tries to open another customer's invoice. Keep the current payment provider and bring me a phased plan. Keep this pass read-only.

Use ordinary language to say which stage you want.

- **Explore** when you want to understand an idea, challenge an assumption, or compare options. Say “Let’s discuss this first” if a message could be read as an instruction to act.
- **Plan** when you want a proposed scope, observable criteria, dependencies, and a way to verify the result. Identify the repository and grant only the access needed to inspect it.
- **Authorize** when you are ready for scoped changes. “Approved. Implement the invoice list and download in the portal workspace. Use test data and bring me the verified result. Production deployment needs my separate approval.”

Mention important preferences such as a deadline, a budget, or behavior that users depend on. The Founder Interface should ask only when missing information would change the outcome or the permitted action. If OpenBot asks for an approval, complete it yourself in OpenBot. [Founder routing](../skills/founder-routing/SKILL.md)

## Practical workflows

Follow up in the direct Founder Interface chat. Replace the details and add only the context that matters. In the last column, “Approval” refers to permission to implement a change. A clear request can authorize a bounded change when the scope is already understood.

| When to use it and what to provide | Copy-ready request | What the team handles and returns | Approval |
| --- | --- | --- | --- |
| **Explore an idea.** Share the audience, problem, and uncertain assumption. | “Explore a pickup scheduler for our food pantry. Compare a shared calendar and a dedicated tool. Keep this exploratory.” | Product clarifies the need, compares options, and proposes a small way to test demand. | Approve implementation separately. |
| **Start a new project.** Give the goal, intended users, workspace, and first milestone. | “Take ownership of planning a volunteer sign-up app in the pantry workspace. Define a small pilot and bring me a plan.” | Product sets observable criteria. Engineering proposes a first increment and its checks. | Approve the scope before the build. |
| **Take ownership of an existing project.** Name the repository, known pain points, and behavior to preserve. | “Assess the appointment portal in its existing repository. Map the main user journeys, how it runs, and where it breaks. Keep the assessment read-only.” | The team traces the current behavior and relevant tests, then returns risks, unknowns, and a short roadmap. | Approve proposed changes separately. |
| **Request an assessment.** State the decision it should inform and what evidence is available. | “Assess whether we can support 50 concurrent staff users. Use the current code and existing test evidence. Give me options and your confidence in each.” | The team inspects evidence, identifies gaps, and proposes checks or decisions. | Approve changes or new test environments separately as needed. |
| **Review and approve a plan.** Identify the plan and any conditions. | “I approve the appointment form changes in the plan above, in the test workspace. Keep reminders and production deployment outside this scope.” | The Founder Interface records the authorization. Engineering coordinates the approved work and returns verification. | This message authorizes the named scope. |
| **Delegate approved implementation.** Point to the agreed plan and evidence you expect. | “Proceed with the approved search improvement. Coordinate internally and show how the new results meet the agreed examples.” | Engineering assigns the implementer and required verifiers. Product decides when designated. | Covered by the cited approval within its scope. |
| **Improve UI or UX.** Describe where users struggle and give a sample journey. | “People miss the pickup confirmation on phones. Walk through the mobile flow and propose a small fix I can review.” | Design traces the experience, including errors and accessibility. Product returns proposed behavior and checks. | Approve the proposed change before implementation. |
| **Improve performance, reliability, accessibility, or security.** Name the affected behavior, environment, and constraint. | “Assess why the portal loads slowly on office Wi-Fi. Measure in the test workspace and propose the smallest improvement with a target we can verify.” | The team establishes a baseline, explains likely causes and risks, and proposes evidence for the fix. | Approve changes and any exceptional access separately. |
| **Investigate and resolve a bug.** Provide steps, expected behavior, and where the team may work. | “In the test workspace, Cancel sometimes submits a booking. Reproduce it, fix the cause within the form, and verify both buttons. Ask if the fix needs wider changes.” | Engineering reproduces the defect and prepares a narrow fix. QA checks the correction and related behavior. | This message authorizes the bounded fix. |
| **Get a Founder-level update.** Name the assignment and upcoming decision or deadline. | “Give me a Founder-level update on appointment search. What’s verified, what’s blocked, and what decision do you need from me?” | The Founder Interface reconciles the current record and returns outcome, evidence, risks, and next step. | Status request. |
| **Give feedback on unsatisfactory work.** Describe what you observed and what success would look like. | “The confirmation still disappears after refresh. Compare this with the agreed criteria and propose a correction.” | The team reproduces the gap, checks whether the requirement or implementation needs correction, and explains what to verify again. | Diagnosis and proposal only. To request the fix, confirm it is covered by the existing scope or approve the change separately. |
| **Review completed work.** Identify the assignment and decision you’re making. | “Show me the final revision, independent review and QA verdicts, Product’s decision, and any checks that are still open.” | The Founder Interface gives one delivery report with evidence and known limits. | Review request. Authorize deployment or release separately when applicable. |
| **Pause or resume work.** Name the assignment and any new constraints. | “Pause the import assignment and save its checkpoint.” Later, “Resume that assignment from its last verified checkpoint under the same scope.” | The owner records completed and outstanding work, checks existing state, and continues only the missing authorized steps. | Existing approval covers valid remaining scope. Changed or unclear authority needs confirmation. |
| **Manage several projects.** Name each project, workspace, priority, and shared dependency. | “Prioritize the portal bug over the pantry pilot today. Keep the assignments in their own repositories and flag any remaining test-environment conflict.” | The Founder Interface and owners reconcile assignments, resource needs, and sequencing. | Priority changes alone grant no new write or release authority. |
| **Run a retrospective.** Name the period, assignments, and friction you observed. | “Review our last three deliveries. Show where I had to intervene twice, where verification was weak, and one change we can try.” | The team compares records and proposes a measured experiment. | Approve shared policy, skill, model, or access changes separately. |

## Two projects from request to delivery

These illustrative conversations show the decisions a Founder might make. The verification outcomes are examples.

### Build a volunteer sign-up pilot

**Founder.** “Our food pantry uses a group chat to fill volunteer shifts. Explore a simple sign-up app for next month’s pilot. Volunteers use their phones. Start with a plan and use synthetic data throughout.”

**Founder Interface.** “Product recommends one journey for the pilot. A volunteer opens a link, sees available shifts, and books one. When the last slot is taken, a second booking must be refused with a clear message. Staff can see the roster. Engineering can build this in your approved pantry workspace and verify it locally. Should volunteers be able to cancel in the first version?”

**Founder.** “Include cancellation so staff don’t have to handle it manually. Approved for local implementation in the pantry workspace. Keep invitations and public deployment outside this scope.”

**Founder Interface.** “Product added an acceptance check that a cancelled booking frees the slot. Delivery implemented the pilot and froze the revision. The Independent Reviewer checked how booking and cancellation affect capacity. Independent QA exercised booking, a full shift, and cancellation through the local interface. Product accepted the pilot against those checks. The report links the exact revision and observations. Testing covered a local synthetic roster, so inviting volunteers is a separate decision.”

The Founder decides the pilot scope and accepts tradeoffs. Product turns “support cancellation” into behavior someone can observe, and Delivery handles the design, implementation, and checks.

### Improve an appointment portal people already use

**Founder.** “Customers say the appointment portal clears the form when a date becomes unavailable. Assess the current portal repository and propose a small fix. Staff rely on the existing reminders and booking records. Keep the assessment read-only.”

**Founder Interface.** “The team found that a conflict redirects people to an empty form. Product proposes keeping their entries on screen, explaining that the time was taken, and letting them choose another time. Engineering recommends a form-level change with the existing booking service. QA would exercise the conflict and a normal booking, then check the reminders using the existing test setup.”

**Founder.** “Approved in the test workspace. Keep the current booking records and reminders working. Ask me before touching the booking service or production.”

**Founder Interface.** “The first verification found the form cleared the contact field on one retry. Engineering fixed that path, then review and QA checked the corrected revision. QA replayed the conflict with a test booking and confirmed that the retained entries let the user choose another time. The normal booking and available reminder checks passed. Product accepted the test-workspace result. The report lists the tested environment and leaves production verification open.”

The read-only assessment helps the team preserve working behavior. A roadmap can start with the smallest verified fix and add separate proposals for remaining debt, ordered by user impact and evidence.

## Managing multiple projects

One team can use its existing Product and Delivery channels for several initiatives where the approved workspaces and tools permit it. ToMeMyBots defines role responsibilities, assignment checkpoints, and coordination rules. The following practices are manual. ToMeMyBots v0.4.1 does not provide an automatic portfolio tracker, scheduler, or enforced project isolation.

- Give each initiative a project name, named repository, approved workspace, and assignment reference. Start a separate direct conversation when it helps keep context distinct. Resume each assignment in its original conversation where possible.
- Set requirements and approval scope per project. Ask a delivery owner to record the repository, branch or working copy, permitted writes, owner, and current candidate. Check actual access in OpenBot if you need project separation. A project name or channel does not change permissions.
- Track each project’s priority, next action, and outstanding decision in a workspace-local record. Before dispatching, check for an existing assignment or overlapping edits. Agree who owns a shared file and sequence shared changes.
- Name limited resources such as a shared test database, simulator, or provider quota. Owners should coordinate scheduling and escalate when two important deadlines, spending limits, or permission needs conflict. A useful escalation explains which work can move and what each choice costs or delays.

## Delegation and approval

State the project and the sharing boundary in the same request. “Review the cart in this workspace. You may ask QA to check the local fixture. Keep customer records and deployment out of scope.” For a private review, say “Keep this in our direct chat. Work alone and do not forward or summarize it.” Keep unrelated projects in separate requests. These instructions guide the team. They cannot enforce access controls.

Within an approved assignment, let the team break down work, select specialists, coordinate handoffs, choose routine implementation details, prepare tests, and make non-destructive corrections. Scope an approval to the project, desired outcome, work location, and any limits that matter. Give the team room to choose how it delivers within that boundary.

Keep decisions that change the commitment with the Founder. Examples include a material product direction change, significant scope expansion, major architecture work outside the plan, new spending, broader permissions, destructive operations, a production deployment, or a public release. If the team reaches a boundary, it should explain what it found, the available options, and the consequence of each before asking you to decide. Complete native approvals yourself where OpenBot requires them.

Autonomy is permission to make routine decisions inside an assignment. Tool permissions determine which files, systems, and actions an agent can access. Team defaults keep access inside the workspace, with Computer Use, Local Scripts, routines, integrations, automatic paid routing, and automatic fallback off. The default for additional API spend is zero. Changes to those settings need their own scope and approval. Use only the access the task needs. [Security and privacy](../SECURITY.md) · [Guided Bootstrap](../BOOTSTRAP.md)

## Verified delivery

Agree on what you should be able to observe before the work begins. “A booking conflict keeps entered information and lets the user choose another time” gives Product and QA something they can check. “Make booking friendlier” gives them a direction that still needs criteria.

Ask for one report covering only the applicable items. A simple saved edit may need just the first two.

1. **The approved outcome and candidate.** Look for the criteria, what changed, and the exact revision or file hashes checked.
2. **The implementer’s checks.** Ask how they exercised the way a user or caller normally uses the change and what happened.
3. **Independent review and QA when required.** Look for separate verdicts on that same candidate, what each checked, and how any findings were resolved. After a correction, renew affected checks on the corrected candidate.
4. **Product acceptance when designated.** Look for the Product Lead’s decision against the agreed criteria and evidence. You still own reserved decisions such as a production rollout.
5. **Remaining limits.** Look for failed, skipped, and unavailable checks, the environment that was used, and any next decision. A test command can succeed while exercising few or none of the important cases.

Proportion the effort to the consequences. For a typo, proofreading the saved change and checking any edited link may be enough. For a booking fix, exercise both a normal booking and the conflict path. For sensitive or irreversible actions, agree on stronger evidence and controls before authorizing the work. [Delivery verification](../skills/delivery-verification/SKILL.md)

## Interruptions and recovery

When a conversation ends unexpectedly, a provider limit is reached, a handoff goes missing, or the evidence is incomplete, ask the Founder Interface to reopen the existing assignment in its original conversation where possible. Have the owner check the persisted files, approval, latest candidate, completed checks, and next unresolved action. A checkpoint is a saved record of those details. If a write might have succeeded, read the current state before retrying.

If provider usage is exhausted, preserve or recover the checkpoint when access is available. Resume after the limit lifts or evaluate an eligible alternative within your approved settings. Automatic fallback and paid routing are disabled by default. Use the [manual routing and recovery rules](../OPERATING-GUIDE.md#continue-without-duplicating-work) for a single affected step. The [model presets](../QUICKSTART.md#model-presets) describe setup choices. If a report says “complete” without evidence, ask which candidate was verified and which checks ran. Reconcile missing handoffs and run the missing checks within the existing authorization. Reconfirm scope if access, project state, or the approval changed.

An earlier lab walkthrough exercised manual same-conversation continuation for setup and channel placement. The team checks pending replies and existing handoffs by default. Native automation requires a compatible host. You may still need to resume manually. See the [separate runtime trial](../OPERATING-GUIDE.md#automatic-quoting-and-recovery) for the conditions that allowed a worker to return a result unattended. For installation problems, use the [Quick Start recovery and readback](../QUICKSTART.md#manifest-derived-manual-recovery-and-readback). For assignments, follow the checkpoint and handoff procedures in [Founder routing](../skills/founder-routing/SKILL.md) and [Engineering delivery](../skills/engineering-delivery/SKILL.md). [Release notes and verification limits](../RELEASE-NOTES.md)

## Improving your organization

For a first comparison, observe five ordinary assignments over a defined period. Keep staffing, model routes, verification scope and handoffs stable while trying the stopping rule. Include unavoidable switches and mark them separately. Use existing records. Treat a small sample as a baseline. Evaluate staffing and handoff changes separately later.

| Question | Evidence to compare |
| --- | --- |
| Did work finish? | Accepted outcomes divided by all starts, including blocked and ongoing work in the denominator. Count unapproved scope additions and manual rescues separately. |
| Was the result reliable? | First-pass acceptance and pre-acceptance corrections per assignment receiving a first verdict. Count accepted work reopened for an original defect separately, using equal follow-up windows. Exclude new requests. |
| Did coordination help? | Compare elapsed time through acceptance, handoff waits, review rounds, substantiated blockers, missed defects and recurring failures by task type. Track unfinished work and its age. |
| Was it economical? | Compare similar tasks and include retries, preparation and review. Report usage, billed cost and measured human time separately. Leave missing observations unknown. |

These measures never add acceptance requirements. A retrospective or skill change is a separate decision after delivery.

- If you repeatedly relay the same details or resolve routine sequencing, clarify the owner, working channel, or acceptance criteria. Ask specialists to resolve routine dependencies directly.
- If people repeat the same reliable procedure across assignments, try capturing it in a reusable skill. Review the proposal, approve the revision, and observe whether it is used correctly. If a role rarely contributes a distinct decision or check, change when you involve it while preserving independent judgments where they matter.
- If hard tasks stall or routine ones consume excessive quota, compare the work and verification outcomes under eligible models and reasoning effort where supported. Use the smallest approved route that meets the assignment and evidence needs. Review contention for provider quota and shared test resources before increasing capacity.
- If defects recur, separate missing context, unclear success criteria, implementation mistakes, and weak verification. Reproduce the issue and add an acceptance check that would catch it. When tools or access are the actual blocker, review the narrow permission needed for a specific task.

Changes to your own organization apply to your installed team. To propose a change to ToMeMyBots itself, prepare a minimal example with the kit version, expected and observed behavior, and redacted evidence. Follow the [project’s support and security guidance](../SECURITY.md) when its reporting channels are available. [What this version has exercised](../RELEASE-NOTES.md)

## Founder quick reference

- “Let’s explore this idea. Do not start implementation yet.”
- “Take ownership of planning this initiative and propose the first milestone.”
- “Challenge my assumptions and recommend the best approach.”
- “Approved. Proceed within the agreed scope.”
- “Coordinate internally and deliver a verified outcome.”
- “Give me a Founder-level update with the next decision I need to make.”
- “Find the root cause and show how the fix addresses it.”
- “Resume from the last verified checkpoint.”
- “Confirm that the required review and verification are complete.”
- “Evaluate the team’s performance and recommend one improvement.”

**General-purpose request**

> Help me achieve [outcome] for [audience] because [reason]. Work in [project or workspace] and respect [constraints]. I’ll consider it successful when [observable result]. For now, [explore, propose a plan, or proceed within this scope]. Bring me decisions that change the scope, cost, access, or release. When work is authorized and complete, show me what was verified and what remains open.
