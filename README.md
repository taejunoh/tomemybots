<p align="center">
  <img src="docs/readme/team.svg" width="1000" alt="ToMeMyBots — ten pixel robots representing the ten team roles">
</p>

<p align="center">
  <a href="https://github.com/taejunoh/tomemybots/releases"><img src="https://img.shields.io/github/v/release/taejunoh/tomemybots?color=805ad5&amp;logo=github" alt="Latest release"></a>
  <a href="https://github.com/taejunoh/tomemybots/releases"><img src="https://img.shields.io/github/downloads/taejunoh/tomemybots/total?color=168763" alt="Total release asset downloads"></a>
  <a href="https://openbot.run/"><img src="https://img.shields.io/badge/OpenBot-10%20roles-3678cd" alt="OpenBot · 10 roles"></a>
  <a href="QUICKSTART.md"><img src="https://img.shields.io/badge/Python-3.11%2B-e6ae42?logo=python&amp;logoColor=white" alt="Python 3.11+"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Standard-MIT-26829e" alt="Standard MIT license"></a>
  <a href="optional/README.md"><img src="https://img.shields.io/badge/RepoFinch-opt--in-e66a43" alt="RepoFinch optional"></a>
</p>

<h2 align="center">Ten roles. One direct chat.</h2>

<p align="center">
  Set up your AI engineering team in <a href="https://openbot.run/">OpenBot</a>.<br>
  Give one agent a goal. It brings in only the roles you need, verifies the work and reports back.
</p>

<p align="center">
  <a href="QUICKSTART.md#guided-bootstrap"><img src="docs/readme/start.svg" height="44" alt="Get started"></a>&nbsp;
  <a href="https://github.com/taejunoh/tomemybots/releases/download/v0.3.0/tomemybots-0.3.0.zip"><img src="docs/readme/download.svg" height="44" alt="Download Standard ZIP for v0.3.0"></a>
</p>

<p align="center">
  <a href="docs/FOUNDER-GUIDE.md">Founder guide</a> ·
  <a href="OPERATING-GUIDE.md">Workflow</a> ·
  <a href="RELEASE-NOTES.md">Releases</a> ·
  <a href="https://github.com/taejunoh/tomemybots/issues">Issues</a>
</p>

## Choose your setup

| v0.3.0 | What you get | Who should use it |
| --- | --- | --- |
| **Standard** · MIT | Ten roles, three core skills, an offline planner and optional RepoFinch discovery. | Start here with your existing OpenBot installation. |
| [Enhanced add-on](https://github.com/taejunoh/tomemybots/blob/v0.3.0/enhancements/openbot/README.md) · PolyForm Noncommercial 1.0.0 | Separate source patches for OpenBot v0.92.0 to carry request context and coordinate pending replies. | For eligible noncommercial users who can build and test an isolated runtime. |

Both setups keep OpenBot sign-in and required approvals. Standard works on its own. Enhanced does not guarantee unattended recovery.

## Start in OpenBot

The release links and setup prompt below apply once v0.3.0 is published. For a local review, [preview a plan offline](#preview-a-plan-offline).

Start with a fresh workspace, Python 3.11+ and an eligible subscription. Check [agent permissions](QUICKSTART.md#guided-bootstrap), then paste this into a direct chat with your setup agent. Review the plan before approving team creation.

```text
Help me set up my AI engineering team using ToMeMyBots:
https://github.com/taejunoh/tomemybots/releases/tag/v0.3.0

Follow the tagged Quick Start's acquisition instructions. Download the
Standard ZIP and matching SHA-256 file into your approved workspace.
Verify the checksum and archive contents before extracting into a new
folder. Read README.md and follow BOOTSTRAP.md. Use my eligible
subscription, ask only essential questions, and show me the installation
plan for approval before provisioning.
```

For a manual install, download the [matching SHA-256 file](https://github.com/taejunoh/tomemybots/releases/download/v0.3.0/tomemybots-0.3.0.zip.sha256) and [verify the archive](QUICKSTART.md#acquisition-instructions-for-the-bootstrap-agent) before extracting it.

Already have a team? [Compare your setup before upgrading](RELEASE-NOTES.md#upgrade-an-existing-team).

## Preview a plan offline

Run from the extracted kit or a checkout with Python 3.11+. The planner uses the standard library, makes no network calls and never provisions resources.

```sh
python3 -B plan.py standard.json scenarios/single-provider.json
python3 -B plan.py standard.json scenarios/hybrid.json
```

The samples use fictional inventory and example eligibility. For a real install, Guided Bootstrap asks up to three essential questions and presents one plan for your approval. Keep paid routing and automatic fallback off.

## Pick a model preset

| Preset | Starting point |
|---|---|
| [Standard](scenarios/single-provider.json) | Default. One eligible subscription can cover the entire team. |
| [Codex](scenarios/codex.json) | GPT-6.3 Astra for new agents. |
| [Claude](scenarios/claude.json) | Claude Opus 5.5 for new agents. |
| [Hybrid](scenarios/hybrid.json) | Astra with Opus as a manual alternate for an authorized step. |
| [Custom](scenarios/custom.json) | Specify the provider, model and effort for each role. |

The three named provider presets use High for Software Architect and Independent Reviewer, Medium for the other eight roles. The planner checks supplied eligibility, capabilities, effort and spend constraints. Verify those facts in your own account. [Preset inputs and examples](QUICKSTART.md#model-presets)

## The ten-role team

The Standard blueprint has three sidebar sections. The Founder Interface works from your direct chat. The Product and Delivery channels carry the team's work.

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

| Task | What the kit asks agents to do | What requires host support |
| --- | --- | --- |
| Pass on the user's scope | Send the assigned step, permitted actions, exclusions and required evidence to the approved recipient. | Attaching the original request automatically requires a compatible OpenBot runtime. |
| Resume a long check | Save the run reference, wait for the required result and verify it once. | Waking a stopped conversation requires a host trigger and a reply path. Routines stay off by default. |

Standard does not install runtime patches or change approval settings. See [what was tested](OPERATING-GUIDE.md#automatic-quoting-and-recovery) before relying on unattended execution.

## Optional skill · RepoFinch discovery

[Search RepoFinch](optional/README.md) for up to three skill repositories by keyword, category, seven-day growth or total GitHub stars. Search terms stay out of the catalog request. The helper only returns candidates. You decide whether to review or install any of them.

The [v0.3.0 Standard ZIP](https://github.com/taejunoh/tomemybots/releases/download/v0.3.0/tomemybots-0.3.0.zip) includes this add-on under `optional/`. Guided Bootstrap registers only the three core skills after approval. [Enable RepoFinch for one agent](optional/README.md#install-for-one-agent) if you want discovery.

Try the helper from the verified kit with Python 3.11+ before enabling it for an agent.

```sh
python3 -B optional/repofinch-skill-discovery/scripts/discover.py --query testing --limit 3
```

This fetches the public catalog and ranks matches locally by seven-day star growth. The helper leaves your installed skills unchanged.

## Verification

Run `python3 -B -m unittest -v test_plan` for the planner and `python3 -B -m unittest discover -s optional -p "test_repofinch.py" -v` for offline discovery checks. Planner success grants no installation authority.

**Historical result · v0.2.1 on OpenBot 0.92.0.** An [isolated backend test](RELEASE-NOTES.md#isolated-backend-test) confirmed that all 10 agents, 3 sections, 2 channels and 3 core skills persisted after reopening the database. RepoFinch was absent by default. After installation on the Founder Interface alone, its helper returned three results from the live catalog. The test used backend modules directly and did not exercise desktop setup or model-driven handoffs.

<details>
<summary>Earlier OpenBot trials</summary>


A clean-room trial of the earlier kit under a separate macOS user used one existing eligible Codex subscription. Setup asked two questions, reused the bootstrap agent, added nine specialists, and registered three skills. The synthetic CLI exercise passed four cases, failed the deliberate negative control, then passed all four again. The technical verdicts and Product acceptance reached the original chat. **9 minutes 2 seconds** elapsed from the first offline check to final verification of that synthetic delivery. Installation time was unrecorded.

The targeted URL trial reached read-only planning in **2 minutes 27 seconds**. The lab used a local release fixture and stopped before provisioning. A separate walkthrough in the existing lab verified manual continuation in the original chat and placement of Product under Product and Delivery under Engineering.

The [official v0.1.0 OpenBot smoke test](RELEASE-NOTES.md#official-v010-openbot-smoke-test) verified acquisition from GitHub and reached a read-only planning result in **4 minutes 11 seconds**. The downloaded kit passed all 24 planner tests and three scenarios. The actual environment plan correctly blocked on existing resources and a separate Founder Interface identity check. No provisioning was authorized or performed. Browser behavior, other providers and platforms, automatic skill selection, autonomous recovery, and exact provider billing remain unverified.

</details>

[Operating guide](OPERATING-GUIDE.md) · [Security and privacy](SECURITY.md) · [Attribution](REFERENCES.md) · [Standard MIT license](LICENSE)

Maintained by Taejun Oh. Use [GitHub Issues](https://github.com/taejunoh/tomemybots/issues) for public questions and bug reports.
