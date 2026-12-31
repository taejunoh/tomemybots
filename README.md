<p align="center">
  <img src="docs/readme/team.svg" width="1000" alt="ToMeMyBots — ten pixel robots representing the ten team roles">
</p>

<p align="center">
  <a href="https://github.com/taejunoh/tomemybots/releases"><img src="https://img.shields.io/github/v/release/taejunoh/tomemybots?color=805ad5&amp;logo=github" alt="Latest release"></a>
  <a href="https://github.com/taejunoh/tomemybots/releases"><img src="https://img.shields.io/github/downloads/taejunoh/tomemybots/total?color=168763" alt="Total release asset downloads"></a>
  <a href="https://openbot.run/"><img src="https://img.shields.io/badge/OpenBot-10%20roles-3678cd" alt="OpenBot · 10 roles"></a>
  <a href="QUICKSTART.md"><img src="https://img.shields.io/badge/Python-3.11%2B-e6ae42?logo=python&amp;logoColor=white" alt="Python 3.11+"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Team%20kit-MIT-26829e" alt="Team kit MIT license"></a>
  <a href="enhancements/openbot/LICENSING.md"><img src="https://img.shields.io/badge/Runtime-PolyForm%20NC-4051a5" alt="Runtime patches · PolyForm Noncommercial"></a>
  <a href="optional/README.md"><img src="https://img.shields.io/badge/RepoFinch-opt--in-e66a43" alt="RepoFinch optional"></a>
</p>

<h2 align="center">Ten roles. One direct chat.</h2>

<p align="center">
  Set up your AI engineering team in <a href="https://openbot.run/">OpenBot</a>.<br>
  Give one agent a goal. It brings in only the roles you need, verifies the work and reports back.
</p>

<p align="center">
  <a href="QUICKSTART.md#update-an-existing-team"><img src="docs/readme/start.svg" height="44" alt="Get started"></a>&nbsp;
  <a href="https://github.com/taejunoh/tomemybots/releases/download/v0.5.2/tomemybots-0.5.2.zip"><img src="docs/readme/download.svg" height="44" alt="Download ToMeMyBots ZIP for v0.5.2"></a>
</p>

<p align="center">
  <a href="docs/FOUNDER-GUIDE.md">Founder guide</a> ·
  <a href="OPERATING-GUIDE.md">Workflow</a> ·
  <a href="RELEASE-NOTES.md">Releases</a> ·
  <a href="https://github.com/taejunoh/tomemybots/issues">Issues</a>
</p>

## Start in OpenBot

Keep your current OpenBot app, account and team. ToMeMyBots brings the Enhanced workflow to your existing agents through operating instructions and three core skills. The owner checks for work already in flight, waits for required replies and verifies the result before reporting back.

**Already have a team?** Paste this request into your existing lead’s direct chat. For a reviewed local kit, point the agent to that folder instead of the release.

```text
Update my existing team in place using ToMeMyBots v0.5.2.
https://github.com/taejunoh/tomemybots/releases/tag/v0.5.2
Follow the tagged Quick Start archive checks. Back up the affected
instructions and skills, compare them with my current setup, and apply
only authorized differences. Preserve my agents, chats, channels,
models, permissions and local edits. Record where the owner can find
the verified audit tool or a manual fallback. Verify changes and report
any limits. Do not install software or patch OpenBot.
```

[Update your existing team](QUICKSTART.md#update-an-existing-team) · [Set up a new team](QUICKSTART.md#url-based-guided-bootstrap) · [Preview a plan offline](#preview-a-plan-offline)

On OpenBot 0.98.1, [choose one route](OPERATING-GUIDE.md#choose-one-delegation-route) for a task. Keep named teammates for work that needs a receipt. An optional model opinion cannot sign off on delivery.

The [optional source patches](enhancements/openbot/README.md) target OpenBot 0.98.1. Existing teams on the official app can keep their current setup. Only a compatible host can enforce runtime checks. Installing skills alone cannot change OpenBot’s completion engine.

For a manual install, download the [matching SHA-256 file](https://github.com/taejunoh/tomemybots/releases/download/v0.5.2/tomemybots-0.5.2.zip.sha256) and [verify the archive](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent) before extracting it.

Already have a team? [Compare your setup before upgrading](RELEASE-NOTES.md#upgrade-an-existing-team).

## Preview a plan offline

Run from the extracted kit or a checkout with Python 3.11+. The planner uses the standard library, makes no network calls and never provisions resources.

```sh
python3 -B plan.py standard.json scenarios/single-provider.json
python3 -B plan.py standard.json scenarios/design-first.json
```

The samples use fictional inventory and example eligibility. For a new team, Guided Bootstrap asks up to three essential questions and presents one plan for your approval. Keep paid routing and automatic fallback off.

## Pick a model preset

| Preset | Starting point |
|---|---|
| [Single provider](scenarios/single-provider.json) | Default. One eligible subscription can cover the entire team. |
| [Codex](scenarios/codex.json) | GPT-6.3 Astra for new agents. |
| [Claude](scenarios/claude.json) | Claude Opus 5.5 for new agents. |
| [Hybrid](scenarios/hybrid.json) | Astra with Opus 5.5 as a manual alternate for an authorized step. |
| [Design First](scenarios/design-first.json) | Opt in to Opus 5.6 High for Design and Frontend, Astra for the other eight roles. Each has a manual alternate. |
| [Custom](scenarios/custom.json) | Specify the provider, model and effort for each role. |

Keep the default if you have one subscription. [Design First setup](QUICKSTART.md#design-first) requires confirmed access to both models at no extra cost. It adds no mandatory reviewers.

Codex, Claude and Hybrid use High for Software Architect and Independent Reviewer, Medium for the other eight roles. The planner checks supplied eligibility, capabilities, effort and spend constraints. Verify those facts in your own account. [Preset inputs and examples](QUICKSTART.md#model-presets)

## The ten-role team

The team blueprint has three sidebar sections. The Founder Interface works from your direct chat. The Product and Delivery channels carry the team's work.

| Section | Roles | Channel |
|---|---|---|
| Operations | Founder Interface | Direct chat |
| Product | Product Lead, Product Designer | Product |
| Engineering | Engineering Lead, Software Architect, Frontend Engineer, Backend Engineer, Platform Engineer, Independent Reviewer, Independent QA | Delivery |

## How delivery works

Use the [handoff and recovery guide](OPERATING-GUIDE.md#continue-without-duplicating-work) when a request is private, a result is pending or a run is interrupted.

> **Example request**
>
> “Fix the empty cart total. It should show $0.00. Verify that adding an item updates the total, then stop.”

For this bounded fix, one engineer makes the change and a separate QA agent checks both totals. The Founder Interface returns the result and the checks that passed.

1. **Agree on the finish line.** Capture the requested result, applicable checks and who may accept it. Reuse facts already supplied.
2. **Choose the smallest team.** L0 runs an existing check. L1 is a reversible single-owner edit. L2 adds independent QA for a bounded fix. L3 coordinates dependent components. L4 protects high-impact changes with separate implementation, review and QA.
3. **Resolve blockers.** Tie each blocker to a failed requirement or material risk. Where ordinary review is required, cap it at one pass and one focused correction check. Keep unmet mandatory checks visible.
4. **Return evidence and stop.** Report the exact result and any residual risk. A suggestion stays optional unless separately authorized.

Three reusable skills support that workflow. [Founder routing](skills/founder-routing/SKILL.md) scopes and resumes assignments. [Engineering delivery](skills/engineering-delivery/SKILL.md) coordinates implementation and handoffs. [Delivery verification](skills/delivery-verification/SKILL.md) defines executable checks and captures separate verdicts.

### What happens automatically?

See [native handoffs and waits](OPERATING-GUIDE.md#native-handoffs-and-waits) for the built-in tools and their limits.

| Task | What the kit asks agents to do | What requires host support |
| --- | --- | --- |
| Avoid duplicate work | Check the assignment, recipient, revision and existing results before retrying. | OpenBot 0.98.1 can reuse a receipt for matching sends in one turn. Check across turns and protect external writes at the destination. |
| Wait for replies | Keep questions and progress reports separate from final evidence. | OpenBot can defer a step that needs a reply. Verify every required result before closing. See the [maintainer notes](enhancements/openbot/README.md) for the source changes and limits. |
| Replace running work | Check all pending assignments to that teammate first. | An interrupt can cancel other requests from the same sender. [Check before stopping](OPERATING-GUIDE.md#replace-work-safely). |
| Pass on the user's scope | Send the assigned step, permitted actions, exclusions and required evidence to the approved recipient. | None. The sender writes the scope into the handoff. |
| Resume a long check | Save the run reference, wait for the required result and verify it once. | Waking a stopped conversation requires a host trigger and a reply path. Routines stay off by default. |

Required approvals remain in force. See [what was tested](OPERATING-GUIDE.md#recovery-limits) before relying on unattended execution.

## Optional skill · RepoFinch discovery

[Search RepoFinch](optional/README.md) for up to three skill repositories by keyword, category, seven-day growth or total GitHub stars. Search terms stay out of the catalog request. The helper only returns candidates. You decide whether to review or install any of them.

The [v0.5.2 ToMeMyBots ZIP](https://github.com/taejunoh/tomemybots/releases/download/v0.5.2/tomemybots-0.5.2.zip) includes this add-on under `optional/`. Guided Bootstrap registers only the three core skills after approval. [Enable RepoFinch for one agent](optional/README.md#install-for-one-agent) if you want discovery.

Try the helper from the verified kit with Python 3.11+ before enabling it for an agent.

```sh
python3 -B optional/repofinch-skill-discovery/scripts/discover.py --query testing --limit 3
```

This fetches the public catalog and ranks matches locally by seven-day star growth. The helper leaves your installed skills unchanged.

## Verification

Use the [decision guide](OPERATING-GUIDE.md#decide-before-expanding-work) for open choices. For parallel delivery, [check a proposed write and its final evidence](docs/DELIVERY-GATE.md). [Compare blinded outcomes and time or memory changes](docs/EVIDENCE-CHECK.md) when a decision depends on them. All checks use supplied data offline. No host hooks or automatic approvals.

[Review five ordinary requests](docs/RUN-AUDIT.md#review-five-real-requests) to compare interventions, delegated work and UI results by model. The offline audit separates missing measurements from confirmed zeros. Track external blockers separately from approvals and pending replies.

- [Compare saved models and observed calls](docs/MODEL-AUDIT.md) before attributing results to a model.
- [Check Design First documents](docs/POLICY-CHECK.md) against the planner.
- [Resume a task, compare interfaces or verify a release](docs/VERIFICATION.md) using existing evidence.

When you want intervention counts, [reconcile the team’s observations offline](docs/RUN-AUDIT.md). A cleanup prompt counts even if it arrives after a worker reports success. Check required evidence before closing the request.

Read back the changed instructions, installed skill revisions and enabled states. Check that unrelated settings stayed intact. During the next authorized assignment, distinguish observed replies and duplicate avoidance from native enforcement. Record any manual resume separately.

Run `python3 -B -m unittest -v test_plan test_run_audit test_model_audit test_policy_check test_release_check test_delivery_gate test_evidence_check` for the planner, handoff instructions and audit and `python3 -B -m unittest discover -s optional -p "test_repofinch.py" -v` for offline discovery checks. Planner success grants no installation authority.

**Historical result · v0.2.1 on OpenBot 0.92.0.** An [isolated backend test](RELEASE-NOTES.md#isolated-backend-test) confirmed that all 10 agents, 3 sections, 2 channels and 3 core skills persisted after reopening the database. RepoFinch was absent by default. After installation on the Founder Interface alone, its helper returned three results from the live catalog. The test used backend modules directly and did not exercise desktop setup or model-driven handoffs.

<details>
<summary>Earlier OpenBot trials</summary>


A clean-room trial of the earlier kit under a separate macOS user used one existing eligible Codex subscription. Setup asked two questions, reused the bootstrap agent, added nine specialists, and registered three skills. The synthetic CLI exercise passed four cases, failed the deliberate negative control, then passed all four again. The technical verdicts and Product acceptance reached the original chat. **9 minutes 2 seconds** elapsed from the first offline check to final verification of that synthetic delivery. Installation time was unrecorded.

The targeted URL trial reached read-only planning in **2 minutes 27 seconds**. The lab used a local release fixture and stopped before provisioning. A separate walkthrough in the existing lab verified manual continuation in the original chat and placement of Product under Product and Delivery under Engineering.

The [official v0.1.0 OpenBot smoke test](RELEASE-NOTES.md#official-v010-openbot-smoke-test) verified acquisition from GitHub and reached a read-only planning result in **4 minutes 11 seconds**. The downloaded kit passed all 24 planner tests and three scenarios. The actual environment plan correctly blocked on existing resources and a separate Founder Interface identity check. No provisioning was authorized or performed. Browser behavior, other providers and platforms, automatic skill selection, autonomous recovery, and exact provider billing remain unverified.

</details>

[Operating guide](OPERATING-GUIDE.md) · [Security and privacy](SECURITY.md) · [Attribution](REFERENCES.md) · [Team kit MIT license](LICENSE) · [Runtime license](enhancements/openbot/LICENSE)

Maintained by Taejun Oh. Use [GitHub Issues](https://github.com/taejunoh/tomemybots/issues) for public questions and bug reports.
