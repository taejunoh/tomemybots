# ToMeMyBots

**Your idea. One call away.**

Give your AI team a goal. Let them finish it.

ToMeMyBots is an open-source starter kit for a ten-role engineering team in OpenBot. Tell the Founder Interface what you want in a direct chat. One person owns the outcome. A copy edit can finish with a single check. A data migration gets independent review, QA and a named acceptance decision.

**[Install v0.2.1](QUICKSTART.md)** · [Founder Guide](docs/FOUNDER-GUIDE.md) · [Operating Guide](OPERATING-GUIDE.md) · [Release notes](RELEASE-NOTES.md)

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

```mermaid
flowchart TD
    founder["Founder"]
    subgraph operations["Operations"]
        founderInterface["Founder Interface"]
    end
    subgraph product["Product section"]
        productLead["Product Lead"]
        designer["Product Designer"]
    end
    subgraph engineering["Engineering section"]
        engineeringLead["Engineering Lead"]
        architect["Software Architect"]
        frontend["Frontend Engineer"]
        backend["Backend Engineer"]
        platform["Platform Engineer"]
        reviewer["Independent Reviewer"]
        qa["Independent QA"]
    end
    founder --> founderInterface
    founderInterface --> productLead
    founderInterface --> engineeringLead
```

## How delivery works

1. **Agree on the finish line.** Capture the requested result, applicable checks and who may accept it. Reuse facts already supplied.
2. **Choose the smallest team.** L0 runs an existing check. L1 is a reversible single-owner edit. L2 adds independent QA for a bounded fix. L3 coordinates dependent components. L4 protects high-impact changes with separate implementation, review and QA.
3. **Resolve blockers.** Tie each blocker to a failed requirement or material risk. Where ordinary review is required, cap it at one pass and one focused correction check. Keep unmet mandatory checks visible.
4. **Return evidence and stop.** Report the exact result and any residual risk. A suggestion stays optional unless separately authorized.

Three reusable skills support that workflow. [Founder routing](skills/founder-routing/SKILL.md) scopes and resumes assignments. [Engineering delivery](skills/engineering-delivery/SKILL.md) coordinates implementation and handoffs. [Delivery verification](skills/delivery-verification/SKILL.md) defines executable checks and captures separate verdicts.

## Optional skill · RepoFinch discovery

[Search RepoFinch](optional/README.md) for up to three skill repositories by keyword, category, seven-day growth or total GitHub stars. Search terms stay out of the catalog request. The helper only returns candidates. You decide whether to review or install any of them.

The [v0.2.1 installation ZIP](https://github.com/taejunoh/tomemybots/releases/download/v0.2.1/tomemybots-0.2.1.zip) includes this add-on under `optional/`. Guided Bootstrap registers only the three core skills after approval. [Enable RepoFinch for one agent](optional/README.md#install-for-one-agent) if you want discovery.

## Verification

Run `python3 -B -m unittest -v test_plan` for the planner and `python3 -B -m unittest discover -s optional -p "test_repofinch.py" -v` for offline discovery checks. Planner success grants no installation authority.

**v0.2.1 on OpenBot 0.92.0.** An [isolated backend test](RELEASE-NOTES.md#isolated-backend-test) confirmed that all 10 agents, 3 sections, 2 channels and 3 core skills persisted after reopening the database. RepoFinch was absent by default. After installation on the Founder Interface alone, its helper returned three results from the live catalog. The test used backend modules directly and did not exercise desktop setup or model-driven handoffs.

### Earlier OpenBot trials

A clean-room trial of the earlier kit under a separate macOS user used one existing eligible Codex subscription. Setup asked two questions, reused the bootstrap agent, added nine specialists, and registered three skills. The synthetic CLI exercise passed four cases, failed the deliberate negative control, then passed all four again. The technical verdicts and Product acceptance reached the original chat. **9 minutes 2 seconds** elapsed from the first offline check to final verification of that synthetic delivery. Installation time was unrecorded.

The targeted URL trial reached read-only planning in **2 minutes 27 seconds**. The lab used a local release fixture and stopped before provisioning. A separate walkthrough in the existing lab verified manual continuation in the original chat and placement of Product under Product and Delivery under Engineering.

The [official v0.1.0 OpenBot smoke test](RELEASE-NOTES.md#official-v010-openbot-smoke-test) verified acquisition from GitHub and reached a read-only planning result in **4 minutes 11 seconds**. The downloaded kit passed all 24 planner tests and three scenarios. The actual environment plan correctly blocked on existing resources and a separate Founder Interface identity check. No provisioning was authorized or performed. Browser behavior, other providers and platforms, automatic skill selection, autonomous recovery, and exact provider billing remain unverified.

[Operating guide](OPERATING-GUIDE.md) · [Security and privacy](SECURITY.md) · [Attribution](REFERENCES.md) · [MIT license](LICENSE)

Maintained by Taejun Oh. Use [GitHub Issues](https://github.com/taejunoh/tomemybots/issues) for public questions and bug reports.
