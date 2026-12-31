# ToMeMyBots release notes

## ToMeMyBots v0.5.2 — OpenBot 0.98.1 compatibility

- Keep the model and account of a delegated task distinct from the defaults of its owner. The host selects the model for the thread’s finish check.
- Reuse the native Codex startup and Claude instruction refresh fixes. The [optional patches](enhancements/openbot/README.md) target OpenBot 0.98.1 and still cover unanswered direct requests, interrupted work and a repeated assignment across turns.

### Upgrade an existing team

[Keep your existing team](QUICKSTART.md#update-an-existing-team). Verify `tomemybots-0.5.2.zip` with `tomemybots-0.5.2.zip.sha256` and the [inventory of 57 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). No new provider, permission or paid plan is required. The kit does not update the desktop app.

## Historical release · ToMeMyBots v0.5.1 — OpenBot 0.98.0 compatibility

- Choose [one delegation route](OPERATING-GUIDE.md#choose-one-delegation-route) for each assignment. Keep named owners for implementation, approvals and independent QA. Use an authorized model for a bounded second opinion only.
- Reconcile queued work and separate threads before replacing a task. Keep existing subscriptions, role assignments and review limits.
- The [maintainer patches](enhancements/openbot/README.md) use the 0.98.0 mailbox indexes. The patches preserve native usage-limit recovery and wait for unanswered direct requests. The kit does not install host code.

### Previous team upgrade to v0.5.1

[Upgrade an existing team](QUICKSTART.md#update-an-existing-team). Verify `tomemybots-0.5.1.zip` with `tomemybots-0.5.1.zip.sha256` and the [inventory of 57 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent).

## Historical release · ToMeMyBots v0.5.0 — Decision and delivery checks

- Compare open choices with an explicit principle, target and disconfirming test. Keep fixed work on the shortest applicable path.
- [Check integration and finish evidence](docs/DELIVERY-GATE.md) against the same candidate. Hold stale proofs, unresolved receipts and duplicate assignments.
- [Review blind comparisons and ABBA runs](docs/EVIDENCE-CHECK.md) offline. Neither tool runs models or writes to OpenBot.

### Previous team upgrade

[Compare local guidance before updating](QUICKSTART.md#update-an-existing-team). The optional source patches remain pinned to OpenBot 0.96.9. Preserve existing model settings and permissions. Verify `tomemybots-0.5.0.zip` against `tomemybots-0.5.0.zip.sha256` and the [57 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent).

## Historical release · ToMeMyBots v0.4.9 — Five-request audits and release records

- [Review five requests](docs/RUN-AUDIT.md#review-five-real-requests) with `run_audit.py --sample`. Compare user interventions, accepted assignments and UI checks by model using anonymized observations.
- Distinguish external blockers from pending approvals and delegated replies. A retry cannot clear an external blocker. These offline checks do not control the running app.
- Maintainers can [compare two tags and draft private release records](docs/VERIFICATION.md#prepare-a-private-release-record) using the repository-only `release_record.py`.

### Previous kit refresh

[Refresh the kit and audit references](QUICKSTART.md#update-an-existing-team) for the new checks. Existing roles, model defaults, skills and OpenBot 0.96.9 source patches are unchanged. Verify `tomemybots-0.4.9.zip` against `tomemybots-0.4.9.zip.sha256` and the [51 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent).

## Historical release · ToMeMyBots v0.4.8 — OpenBot 0.96.9 compatibility

- The [optional runtime patches](enhancements/openbot/README.md) now target [OpenBot 0.96.9](https://github.com/openbot-hub/openbot/tree/60d3e8fad1b308de5e7bd7ee894a781b5f8abc26). They keep outstanding direct replies pending, distinguish questions from final replies and reuse receipts for matching assignments that are still in progress.
- OpenBot handles local script completion and workflow runs. Keep the existing safeguards for external writes. A retry can still have side effects.

### Previous upgrade guidance

[Existing teams](QUICKSTART.md#update-an-existing-team) can keep their profiles, subscriptions, skills and routing. The kit leaves the installed app untouched. Maintainers should use a clean checkout and review the [runtime license](enhancements/openbot/LICENSING.md).

Verify `tomemybots-0.4.8.zip` against `tomemybots-0.4.8.zip.sha256` and the [51 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent).

## Historical release · ToMeMyBots v0.4.7 — Offline verification

- Compare [saved routes, preflight evidence and observed model calls](docs/MODEL-AUDIT.md). Missing evidence stays unknown.
- [Replay a request](docs/RUN-AUDIT.md) to distinguish approvals, outstanding replies, interrupted work, duplicate starts and premature completion. Existing summary records still work.
- Check [Design First policy consistency](docs/POLICY-CHECK.md) and [release assets](docs/VERIFICATION.md#check-a-release) offline.

[Update an existing team](QUICKSTART.md#update-an-existing-team) without changing model defaults or host code. Verify `tomemybots-0.4.7.zip` against `tomemybots-0.4.7.zip.sha256` and the [51 files](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent) before use. There is no automatic data collection.

## Historical release · ToMeMyBots v0.4.6 — Optional Design First routing

- Choose [Design First](QUICKSTART.md#design-first) to propose Opus 5.6 High for Design and Frontend. Astra covers the other eight new agents. The alternate uses the same effort and requires a manual decision.
- Keep Standard with a single eligible subscription. The original presets retain their model choices. The planner blocks Design First if either required route lacks capability, effort support or confirmed eligibility without extra spend.
- Frontend owns routine UI work. Check the rendered result and reserve Design and independent QA for tasks that need them.

### Upgrade to v0.4.6

[Update in place](QUICKSTART.md#update-an-existing-team). Existing settings stay in place unless you explicitly choose a model change. No changes to core skills or the optional OpenBot 0.96.8 source patches are required.

Verify `tomemybots-0.4.6.zip` against `tomemybots-0.4.6.zip.sha256` using [these steps](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). The kit contains 42 files, including eight example scenarios. [Runtime licensing](enhancements/openbot/LICENSING.md)

## Historical release · ToMeMyBots v0.4.5 — Required replies on OpenBot 0.96.8

- Preserve native queued-answer hints and nested handoffs. A delegated task can still be waiting on another teammate.
- The optional source patch targets [OpenBot 0.96.8](https://github.com/openbot-hub/openbot/tree/e7215f207cf03d9daac9febdd1548f1caca98127). It keeps separate required replies pending, preserves linked questions and guards narrowly scoped repeats across turns. Native handoff reports keep their own identifiers.
- The team kit leaves your installed app unchanged. It does not provide a universal guarantee against duplicate external writes or manual continuation.

### Upgrade from v0.4.4

[Update in place](QUICKSTART.md#update-an-existing-team). From v0.4.4, merge the waiting guidance into your existing operating instructions. Keep assignments, local edits, current approvals and active work. No role recreation or new permissions are required. Maintainers should use a fresh pinned checkout instead of stacking patch sets.

Verify `tomemybots-0.4.5.zip` against `tomemybots-0.4.5.zip.sha256` using [these steps](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). Review [runtime terms](enhancements/openbot/LICENSING.md).

## Historical release · ToMeMyBots v0.4.4 — OpenBot 0.96.5 handoffs

- Keep a queued assignment pending. Report a missing approval or answer once. Check the original receipt before sending work again in another turn.
- OpenBot 0.96.5 can reuse a receipt for identical sends in one turn. Keep the destination's own protection for external writes.
- The source patch defers premature checks when required replies are pending and no plan steps remain. It preserves linked questions, reports the last interrupted assignment and guards against resending active work while processing a sibling reply. Native same-turn handling stays in place.
- The [maintainer workflow](enhancements/openbot/README.md) targets the [OpenBot 0.96.5 release commit](https://github.com/openbot-hub/openbot/tree/129f5e0d544aeb2ff89c1484bc9072a972f1313a). Use a clean checkout. Installing the team kit leaves the official app unchanged.

### Previous upgrade from v0.4.3

[Update in place](QUICKSTART.md#update-an-existing-team). From v0.4.3, compare the operating guide, founder-routing and engineering-delivery with your local edits. Keep existing agents, approvals, channels, permissions and work in progress.

Download `tomemybots-0.4.4.zip` and `tomemybots-0.4.4.zip.sha256`. [Verify the full archive](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). Review [separate runtime terms](enhancements/openbot/LICENSING.md) before using the source patch.

## Historical release · ToMeMyBots v0.4.3 — Safer handoffs and recovery

- Before replacing work, check for other assignments to the same teammate. One interrupt can cancel several queued messages. [Inspect the queue and saved effects](https://github.com/taejunoh/tomemybots/blob/v0.4.3/OPERATING-GUIDE.md#replace-work-safely) even when the tool reports an error.
- Keep clarification questions open until final evidence arrives. Reconcile missing checks after a teammate stops. Respect user cancellations.
- Save a verified location for the [offline audit](https://github.com/taejunoh/tomemybots/blob/v0.4.3/docs/RUN-AUDIT.md#use-it-with-an-existing-team). Existing teams can count manually if the kit is unavailable.
- The [maintainer patch](https://github.com/taejunoh/tomemybots/blob/v0.4.3/enhancements/openbot/README.md) targets outstanding replies, the last teammate stopping and repeated sends during an active handoff. The regression checks address unrelated turns and invalid test selections. These source changes require a compatible OpenBot build. The team update leaves the official app unchanged.

### Upgrading to v0.4.3

[Update in place](https://github.com/taejunoh/tomemybots/blob/v0.4.3/QUICKSTART.md#update-an-existing-team). From v0.4.2, compare the operating guide, Founder Interface and Engineering Lead instructions, and the founder-routing and engineering-delivery skills with your local edits. Preserve agent identities, settings and ongoing work. Keep the existing approval requirements.

Download `tomemybots-0.4.3.zip` and `tomemybots-0.4.3.zip.sha256`. [Verify the full archive](https://github.com/taejunoh/tomemybots/blob/v0.4.3/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). Review [separate runtime terms](https://github.com/taejunoh/tomemybots/blob/v0.4.3/enhancements/openbot/LICENSING.md) before using the source patch.

## Historical release · ToMeMyBots v0.4.2 — A smaller runtime patch for OpenBot 0.94.1

- The guide now covers new chats for unrelated projects, follow-ups to running work, stopped teammates and channel memory. It uses tools already in OpenBot.
- The source patch keeps one change. When one request needs several teammate replies, the completion check waits for the replies still in progress. It targets OpenBot 0.94.1 and replaces the v0.4.1 patch.
- **Fix for maintainers.** With the v0.4.1 patch, stopping a teammate could prevent the completion check from running at all. A teammate stopped before the other reply arrives no longer blocks it. See the [remaining limit](https://github.com/taejunoh/tomemybots/blob/v0.4.2/enhancements/openbot/README.md#known-limits).
- Removed from the patch: the item checker, project quotation, duplicate-send suppression, welcome-question skip and rewritten continuation note. The official app does not suppress duplicate sends or skip welcome questions, so follow the handoff instructions.
- The official app is unchanged. Scripted tests do not measure how often a live model continues too early.

### Upgrading to v0.4.2

Follow the [in-place instructions](https://github.com/taejunoh/tomemybots/blob/v0.4.2/QUICKSTART.md#update-an-existing-team). From v0.4.1, compare the operating guide, founder-routing and engineering-delivery with your local edits. Role instructions, agents, channels, models and permissions have not changed.

Download `tomemybots-0.4.2.zip` and `tomemybots-0.4.2.zip.sha256`. [Verify all 41 entries](https://github.com/taejunoh/tomemybots/blob/v0.4.2/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). Review [separate runtime terms](https://github.com/taejunoh/tomemybots/blob/v0.4.2/enhancements/openbot/LICENSING.md) before using the source patch.

## Historical release · ToMeMyBots v0.4.1 — Track approvals through final delivery

- The owner checks required evidence after workers finish. Pending independent checks stay open.
- Use run-specific temporary storage. Keep cleanup separate from evidence collection and preserve required platform approvals.
- Count distinct requests across the team through final reporting. A prompt alone cannot establish a manual click. Try the optional [offline audit](https://github.com/taejunoh/tomemybots/blob/v0.4.1/docs/RUN-AUDIT.md).
- Maintainers can test the included source patches against OpenBot v0.93.0. The patches retain the host’s earlier-topic check. Scripted backend tests exercise duplicate handoffs and pending replies. The team update does not modify the installed app.

### Upgrading to v0.4.1

Follow the [in-place instructions](https://github.com/taejunoh/tomemybots/blob/v0.4.1/QUICKSTART.md#update-an-existing-team). Compare Founder Interface, Engineering Lead and Independent QA responsibilities and the three core skills with local edits. Preserve the current team, access and approval settings. The offline audit needs no installation.

Download `tomemybots-0.4.1.zip` and `tomemybots-0.4.1.zip.sha256`. [Verify all 41 entries](https://github.com/taejunoh/tomemybots/blob/v0.4.1/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). Review [separate runtime terms](https://github.com/taejunoh/tomemybots/blob/v0.4.1/enhancements/openbot/LICENSING.md) before using the source patches.

## Historical release · ToMeMyBots v0.4.0 — One kit for your existing OpenBot team

The guide now covers native reply tracking and authorized external waits. The pinned runtime patch limits duplicate suppression to active, unanswered handoffs so a later recheck can run.

### Upgrading to v0.4.0

[Update in place](https://github.com/taejunoh/tomemybots/blob/v0.4.0/QUICKSTART.md#update-an-existing-team) with your current app and account. Back up the affected settings and skill revisions, apply only authorized differences and verify the saved result. Keep your existing team, channels, permissions and history. The planner is for new setups.

Enhanced handoff and recovery procedures are the default. Agents check existing work before retrying, wait for required replies and verify completion. Native enforcement and automatic quoting depend on the running host. A manual resume may still be necessary.

Download `tomemybots-0.4.0.zip` and `tomemybots-0.4.0.zip.sha256`. [Verify all 38 entries](https://github.com/taejunoh/tomemybots/blob/v0.4.0/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). The [MIT license](LICENSE) covers team materials. The included [maintainer source patches](https://github.com/taejunoh/tomemybots/blob/v0.4.0/enhancements/openbot/LICENSING.md) carry separate terms and are outside agent setup.

## Historical release · ToMeMyBots v0.3.0 — Standard and Enhanced

[v0.3.0 downloads](https://github.com/taejunoh/tomemybots/releases/tag/v0.3.0)

| Package | Archive | Matching checksum |
| --- | --- | --- |
| Standard | `tomemybots-0.3.0.zip` | `tomemybots-0.3.0.zip.sha256` |
| Enhanced add-on | `tomemybots-enhanced-0.3.0.zip` | `tomemybots-enhanced-0.3.0.zip.sha256` |

Start with the [29-file Standard kit](https://github.com/taejunoh/tomemybots/blob/v0.3.0/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). It includes the three README graphics and leaves OpenBot untouched. The [Enhanced add-on](https://github.com/taejunoh/tomemybots/blob/v0.3.0/enhancements/openbot/README.md) is a separate patch bundle for OpenBot v0.92.0 under PolyForm Noncommercial 1.0.0. Read its license and build instructions before use. Keep official sign-in and required approvals in place.

The Standard blueprint and three core skills now describe how to respect private requests, limit each handoff to one project and resume work without sending the same task twice. A progress message leaves required checks open. The [operating guide](OPERATING-GUIDE.md#continue-without-duplicating-work) includes a sample handoff and a recovery table.

### Upgrading to v0.3.0

Keep your agent identities, workspaces and permissions. Compare the Founder Interface, Engineering Lead, Independent QA and Delivery channel instructions in [standard.json](standard.json) with the installed versions. Review the three [core skills](OPERATING-GUIDE.md#native-skills) from the same revision. Apply only approved differences and read back the saved revisions. Preserve local edits and record the previous instructions for rollback.

Standard installs no runtime patch. Routines remain disabled by default. Neither package guarantees background recovery. The published v0.2.1 ZIP and its checksum are unchanged.

## Historical release · ToMeMyBots v0.2.1 — Optional RepoFinch discovery

The [official kit](https://github.com/taejunoh/tomemybots/releases/tag/v0.2.1) includes the skill, its Python helper, offline tests and [single-agent installation guide](optional/README.md). The helper fetches the public catalog and filters locally. It returns up to three GitHub repositories and never installs the candidates.

Download `tomemybots-0.2.1.zip` with `tomemybots-0.2.1.zip.sha256`. Verify the [26-file manifest](https://github.com/taejunoh/tomemybots/blob/v0.2.1/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent) before extraction.

## Upgrading from v0.2.0

The three core skills, blueprint and planner are unchanged. Existing teams can keep their current setup. To add discovery, extract the verified kit into a new directory and follow the [opt-in instructions](optional/README.md#install-for-one-agent). Compare existing revisions first. You do not need to recreate the team or change provider settings.

## Verification scope

The release ZIP passed 33 planner tests and 12 offline discovery tests on each of Python 3.11, 3.14 and 3.15. Five planner scenarios produced reviewable plans. Unknown inventory and name collisions triggered the expected blockers. A separate live catalog query also succeeded.

### Isolated backend test

After release, a test harness used the checksum-verified v0.2.1 ZIP and the [Codex example plan](scenarios/codex.json) with an empty database and a separate workspace. It called [OpenBot 0.92.0](https://github.com/openbot-hub/openbot/tree/v0.92.0) backend modules directly under Node.js 24. The harness reopened the database after each installation stage and checked all ten agents.

- **Team setup.** All 10 agent profiles retained their instructions, model settings and workspace restrictions. The 3 sections and 2 channels retained their assignments. Product appeared under Product and Delivery under Engineering, with the expected members and leads.
- **Core skills.** Each of the three core skills was installed at revision 1 on its assigned roles. RepoFinch was absent from every agent’s installed skills and chat skill list.
- **Optional discovery.** Only the Founder Interface received RepoFinch revision 1. Its installed skill and script matched the ZIP byte for byte. Running the installed helper with `--query testing --sort growth --limit 3` returned 3 of 10 matches at test time. No candidate repository was installed or executed.

A separate local run of the [status tally exercise](OPERATING-GUIDE.md#synthetic-test-contract) passed all four cases. Changing the expected duplicate result caused only that case to fail. Restoring the expectation brought all four back to passing with the same program.

The test did not cover desktop Guided Bootstrap, approval prompts, account sign-in, provider eligibility or billing. No model invoked a skill or handed work to another agent during this run.

---

## Historical release · v0.2.0 — Efficient Agent Orchestration

- Choose Standard, Codex, Claude, Hybrid or Custom in the offline planner. Existing scenarios without a preset use Standard. Hybrid proposes a manual alternate and keeps automatic fallback off.
- Select only the roles the work requires. Define the outcome once, cap ordinary review, and finish when required checks and acceptance pass. Keep independent checks for consequential changes.
- Track completion across all started work, including blocked items. Report residual risks separately from blockers.
- The [official kit](https://github.com/taejunoh/tomemybots/releases/tag/v0.2.0) now includes the Founder Guide and four additional examples. Use `tomemybots-0.2.0.zip` and `tomemybots-0.2.0.zip.sha256`. Check the [22-file manifest](https://github.com/taejunoh/tomemybots/blob/v0.2.0/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent).

## Upgrading from v0.1.0

Extract into a fresh directory. Keep your existing namespace and identities. Compare the new role instructions and skills with your saved versions, preserve local edits and review the changes before applying anything. Reuse existing resources only after verifying their identities in OpenBot. A collision blocker does not authorize overwriting a workspace. Run the [offline examples](QUICKSTART.md#manifest-derived-manual-recovery-and-readback) before choosing a different preset. No automatic migration or account change occurs.

## v0.2.0 verification scope

The packaged planner passed 33 tests on Python 3.11, 3.14 and 3.15. Five example scenarios produced reviewable proposals. Unknown inventory and name collisions produced the expected blockers. Every scenario kept installation unauthorized. Live provider eligibility, an OpenBot installation, model switching and billing require separate verification. Earlier trial results below apply to earlier versions only.

---

## Historical release · v0.1.0

This release includes the Standard ten-role blueprint, Guided Bootstrap, the deterministic planner and manual fallback, three reusable skills, and the synthetic status-tally CLI exercise. Product and Delivery are the two working channels.

## Source and install kit

The repository source includes the Founder Guide and its navigation links. The custom `tomemybots-0.1.0.zip` install kit omits the Founder Guide and contains the 17 files listed in [v0.1.0 Quick Start](https://github.com/taejunoh/tomemybots/blob/v0.1.0/QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent). GitHub’s generated source archives contain the repository tree. Use the custom install kit and its matching `tomemybots-0.1.0.zip.sha256` for Guided Bootstrap.

The clean-room delivery exercise, existing-organization walkthrough, and targeted local acquisition test describe earlier kits tested under the former CrewRoot name.

## Clean-room installation and delivery

The operator used a separate standard macOS account and one eligible Codex subscription. The host OpenBot bundle was verified as 0.83.0. The lab's in-app version and the exact selected Codex version after the runtime update were unavailable in the exercise record.

The installation asked two questions, reused the bootstrap agent as Founder Interface, and added nine specialists, three sections, two channels, and three registered skills. The operator sent a manual continuation after check-ins. The channels initially landed under Unassigned.

The synthetic CLI exercise passed four cases, rejected a deliberately wrong expectation, and passed all four again. Separate implementation, review, QA, and Product decisions reached the Founder Interface. The record shows revision 1 skill use in the exercised roles. The interval from the first offline check to final Founder Interface verification was 9 minutes 2 seconds. Installation duration, provider token totals, and billed usage were unavailable.

## Targeted follow-up in the existing lab

The operator reported a read-only plan in the original Founder Interface conversation, followed by explicit authorization and exactly two sidebar assignment requests. A fresh OpenBot readback showed Product in Product and Delivery in Engineering. Channel identities, names, leaders, member rosters, titles, instructions and open status matched. Section records, agent-to-section mappings and agent order matched. Neither move showed an additional native approval card. Verification was saved and returned in the original conversation.

This walkthrough covered placement and manual same-conversation continuation in the existing lab. Its readback did not expose memory isolation, stored memories, channel artwork, or channel-specific routines. The walkthrough issued no writes to agent configurations, skills or permissions. Those settings were outside the comparison. A fresh install of all revised procedures was outside this walkthrough.

## Targeted URL acquisition

In the isolated macOS lab, OpenBot 0.85.0 and Python 3.9.6 were reported. The lab staged the earlier editorial v0.1.0 ZIP using a local fixture, matched its pinned SHA-256, verified exactly 17 regular files, and read both setup guides. Six controls rejected a missing asset, a bad checksum, an unsafe path, a symlink, an unexpected file, and an occupied destination. No rejected case extracted files or ran bundled code. The collision preserved the existing file.

The example plan reached `ready-for-user-review`. The actual environment plan was blocked on existing resources and identity confirmation. Both retained `installation_authorized: false`. The Founder reported that same-chat checkpoint reuse skipped another download, extraction, and planner run. The initial exercise took approximately 147.223 seconds (2 minutes 27 seconds) through read-only planning. It made no organization or settings changes. Full installation duration remains unmeasured. Local Scripts settings, the exact Codex runtime, channel memory settings, and provider billing were unavailable for independent verification.

## Official v0.1.0 OpenBot smoke test

The official release smoke test passed all 10 acquisition and read-only planning objectives in **4 minutes 11 seconds**. The run used OpenBot 0.86.1, Python 3.11.18, and GPT-6.2-Sol Medium through an existing Codex subscription.

- The run verified the official GitHub release metadata and anonymously downloaded the ZIP and checksum over HTTPS. The ZIP matched the published checksum, the approved SHA-256, and GitHub’s asset digest. All 17 expected files were safely extracted and verified. Two local verification retries reused the original downloads.
- All 24 planner tests passed. The single-provider scenario reached `ready-for-user-review`. The unknown-environment and collision scenarios returned `blocked`, as expected.
- The actual environment plan correctly blocked on 14 existing name collisions and a separate Founder Interface identity check. `installation_authorized` remained `false`. No provisioning was authorized or performed.
- The before-and-after snapshots matched across the organization inventory and settings exposed to the read-only checks. The run recorded zero organization configuration writes and zero paid API calls. It saved a verified continuation checkpoint and required no manual intervention or native approval.

The Local Scripts toggle could not be read. Local Scripts was neither used nor changed. Exact provider billing and the managed Codex runtime version were unavailable. The inventory comparison did not audit channel memory contents or hidden provider settings. The test ended at read-only planning. Full provisioning from the public URL, automatic recovery, other operating systems, and other providers remain unverified. The manual ZIP remains the setup fallback, and manifest-derived manual setup remains the recovery path. [Quick Start](QUICKSTART.md)

## Compatibility and scope

- The release baseline is the recorded macOS, OpenBot and Codex subscription setup. The local acquisition trial used OpenBot 0.85.0. The official URL smoke test covered acquisition and read-only planning in OpenBot 0.86.1. Other operating systems and providers remain untested. The supported planner baseline remains Python 3.11 or later. The laboratory spot check on Python 3.9.6 did not cover the compatibility suite.
- Browser behavior, general automatic skill selection, fully autonomous recovery and the desktop placement fallback were outside the recorded targeted walkthrough.
- Native Transfer, additional organization profiles and ToMeMyBots-managed updates are outside v0.1.0. Paid API routing is optional and disabled by default.
