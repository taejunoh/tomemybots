# ToMeMyBots

**Your idea. One call away.**

An open-source starter kit for building your own AI organization.

Start by sharing your goal with your Founder Interface in a direct chat. The team coordinates the implementation, reviews and tests it independently, and brings back the evidence and Product’s acceptance decision.

ToMeMyBots gives founders one place to set direction and make decisions while Product and Engineering own the work. It runs in OpenBot with an existing eligible AI subscription. One eligible subscription can cover all ten roles. Paid API routing is optional and off by default.

**[Start with Quick Start](QUICKSTART.md).** Give your OpenBot agent the pinned GitHub release URL. Ask it to stage and verify the kit, then present a plan for your approval. Guided Bootstrap asks zero to three essential questions based on what it already knows. A deterministic Python planner uses the Standard blueprint and environment facts to propose roles, routes, permissions and setup steps. Review the plan before authorizing any installation.

**[Read the Founder Guide](docs/FOUNDER-GUIDE.md)** after setup to plan work, make decisions, and review verified results.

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

1. **Agree on the outcome.** The Founder Interface captures your objective and routes it to Product for observable acceptance criteria.
2. **Implement and self-check.** The Engineering Lead assigns an implementer, who runs the relevant checks. Engineering records the exact revision or file hashes for verification.
3. **Review and test independently.** A separate reviewer checks the change and its risks. QA separately runs the acceptance checks against the same candidate. Engineering sends the result and both verdicts back to the Founder Interface.
4. **Accept and report.** Product records its decision against that evidence. The Founder Interface returns the verified result and any open issues to you.

Three reusable skills support that workflow. [Founder routing](skills/founder-routing/SKILL.md) scopes and resumes assignments. [Engineering delivery](skills/engineering-delivery/SKILL.md) coordinates implementation and handoffs. [Delivery verification](skills/delivery-verification/SKILL.md) defines executable checks and captures separate verdicts.

## What was tested

A clean-room trial of the earlier kit under a separate macOS user used one existing eligible Codex subscription. Setup asked two questions, reused the bootstrap agent, added nine specialists, and registered three skills. The synthetic CLI exercise passed four cases, failed the deliberate negative control, then passed all four again. The technical verdicts and Product acceptance reached the original chat. **9 minutes 2 seconds** elapsed from the first offline check to final verification of that synthetic delivery. Installation time was unrecorded.

The targeted URL trial reached read-only planning in **2 minutes 27 seconds**. The lab used a local release fixture and stopped before provisioning. A separate walkthrough in the existing lab verified manual continuation in the original chat and placement of Product under Product and Delivery under Engineering.

The [official v0.1.0 OpenBot smoke test](RELEASE-NOTES.md#official-v010-openbot-smoke-test) verified acquisition from GitHub and reached a read-only planning result in **4 minutes 11 seconds**. The downloaded kit passed all 24 planner tests and three scenarios. The actual environment plan correctly blocked on existing resources and a separate Founder Interface identity check. No provisioning was authorized or performed. Browser behavior, other providers and platforms, automatic skill selection, autonomous recovery, and exact provider billing remain unverified.

[Operating guide](OPERATING-GUIDE.md) · [Security and privacy](SECURITY.md) · [Attribution](REFERENCES.md) · [MIT license](LICENSE)

Maintained by Taejun Oh. Use [GitHub Issues](https://github.com/taejunoh/tomemybots/issues) for public questions and bug reports.
