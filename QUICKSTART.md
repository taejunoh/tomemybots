# Quick Start

## Update an existing team

Use your current OpenBot app and direct conversation with the responsible agent. The Enhanced workflow comes from operating instructions and skills. No new account, app, profile, team or planner run is required for this path.

1. Use the [existing-team request](README.md#start-in-openbot). Verify the [archive and file list](#acquisition-instructions-for-the-bootstrap-agent) before using the kit. A verified local copy can be reused.
2. Identify the existing roles by responsibility. Save a private, restorable copy of affected instructions, skill files, revisions, assignments and enabled states. Pause changes to any target that is busy, unclear or cannot be backed up.
3. Compare the team’s actual instructions and procedures with `standard.json` and the three [core skills](OPERATING-GUIDE.md#native-skills). Preserve local names, access, models, channels, conversations, project restrictions and edits. Reuse equivalent policies and skills. Never register duplicates or replace the whole organization.
4. Apply only authorized differences through supported controls. Reuse valid approvals. Report remaining decisions together. Verify each saved change and the unchanged settings. If verification fails, restore only affected changes from the backup, preserve subsequent edits and verify again.
5. In the owner's private update record, save the release tag, approved workspace-relative kit folder and verified hashes for `run_audit.py` and `docs/RUN-AUDIT.md`. Check that the owner can locate both files from their own workspace. If the kit is outside their scope, record “manual audit” and the [counting rules](docs/RUN-AUDIT.md#record-rules). Do not widen access or run an audit during setup.

**Upgrading from v0.5.1.** Keep the current skills, team and model settings. Verify the new kit in a separate folder and update its references and file hashes. For a custom build, start with clean OpenBot 0.98.1 source. Do not stack patches or reuse the 0.98.0 manifest.

**Upgrading from v0.5.0.** Compare the [delegation rules](OPERATING-GUIDE.md#choose-one-delegation-route) with local guidance. Keep the existing roster, model choices, skills and approvals. Keep the previous kit and back up affected documents before updating references. On older hosts keep the named route. If a check fails, restore only unchanged targets from the backup. The optional patches require a fresh 0.98.1 source checkout.

**Upgrading from v0.4.9.** Verify the kit, retain the previous folder and compare the operating guide and founder-routing procedure with local edits. Reuse existing assignments and equivalent skills. Test changed judgment rules on a representative task and a simple control before adoption. Refresh the kit references and hashes in step 5. Keep the installed app, model routes, permissions and mandatory checks. The [delivery](docs/DELIVERY-GATE.md) and [comparison](docs/EVIDENCE-CHECK.md) tools work offline without model access. Verify their hashes against the reviewed kit before use. Do not grant script access to run them.

**Upgrading from v0.4.8.** Keep your team and installed app. To use the five-request audit or external blocker events, verify the new kit, update its references and refresh both audit hashes in step 5. No skill registration, runtime patch or model change is needed.

**Upgrading from v0.4.7.** Existing teams can keep their skills, routes, permissions and operating instructions. If you use a versioned kit, stage the verified files in a new folder and check references before retiring the previous folder. For a custom build, start with the [pinned OpenBot 0.98.1 source](enhancements/openbot/README.md). Keep the previous checkout for rollback. Never stack patches or edit an installed app.

**Upgrading from v0.4.6.** Refresh the verified kit and the audit hashes together. The earlier summary input remains valid. The [new offline checks](docs/VERIFICATION.md) are optional. Keep the current model assignments by default. The core skills and role manifest are unchanged. If you choose [Design First](#design-first), match the role keys below to existing agents by responsibility, including local aliases. Compare each proposed provider, model, effort and alternate with the saved profile. Apply only approved differences to idle agents. Restore the previous values if readback fails. Keep the previous kit until verification succeeds.

**Upgrading from v0.4.4.** Merge the updated waiting guidance in the operating guide. Existing role skills need no edits. Match existing roles by their assignments and local aliases before creating anything. A planner name check alone cannot identify renamed agents. Refresh the audit reference if the verified kit moved or its hashes changed. Keep existing role assignments and permissions. The maintainer patch targets OpenBot 0.98.1 and requires a clean source checkout. Never apply it over the v0.4.4 patch.

**Host capabilities.** Keep mandatory approvals in force. The [included source patches](enhancements/openbot/README.md) are for maintainers. On the official client, follow the procedures in the [operating guide](OPERATING-GUIDE.md#recovery-limits). Report native automation as unverified unless confirmed on the running host.

## Before you start

The following provisioning steps apply to **new teams only**. Use Python 3.11 or newer for the planner and an approved workspace where you may create agents and channels. Confirm access for your [model preset](#model-presets). Keep paid routing and automatic fallback off. Review [platform and provider terms](REFERENCES.md).

<a id="guided-bootstrap"></a>

## URL-based Guided Bootstrap

Already have agents? [Update them in place](#update-an-existing-team) instead.

Open a direct chat with a bootstrap agent on your eligible subscription. Give it workspace-only access and leave Computer Use and Local Scripts off. The agent needs a regular shell with HTTPS access to public GitHub, permission to write inside its own workspace, and Python 3.11 or newer for the planner.

Paste this request and optionally add your goal and preferred preset. The default model preset works with one eligible subscription.

```text
Help me set up my AI engineering team using ToMeMyBots:
https://github.com/taejunoh/tomemybots/releases/tag/v0.5.2

Follow the tagged Quick Start's acquisition instructions. Download the ToMeMyBots ZIP and matching SHA-256 file into your approved workspace. Verify the checksum and archive contents before extracting into a new folder. Read README.md and follow BOOTSTRAP.md. Use my eligible subscription, ask only essential questions, and show me the installation plan for approval before provisioning.
```

The installation kit includes the Founder Guide, eight example scenarios and [optional RepoFinch discovery](optional/README.md). Guided setup leaves RepoFinch disabled and makes no catalog requests. If the release or the shell is unavailable, permissions prevent a required check, or verification fails, stop acquisition and use the [manual ZIP fallback](#manual-zip-fallback) with a verified copy.

### Acquisition instructions for the bootstrap agent

Read this section from the repository at tag `v0.5.2` before downloading or extracting either asset. Use the file list below to check the ZIP.

1. Resolve the pinned `taejunoh/tomemybots` release tagged `v0.5.2`. Public GitHub release metadata is available at `https://api.github.com/repos/taejunoh/tomemybots/releases/tags/v0.5.2`. Require the published release and these two uploaded assets from it: `tomemybots-0.5.2.zip` and `tomemybots-0.5.2.zip.sha256`. Use their HTTPS download URLs from the release metadata and verify redirect destinations are GitHub release-asset hosts. Reject draft or prerelease records, source snapshots, mirrors, and substituted assets. Record the tag, asset URLs and digest.
2. Stage the downloads inside the approved workspace. Require a single valid SHA-256 record for `tomemybots-0.5.2.zip` and match it to the downloaded bytes before extraction or execution. Stop on a missing asset, unexpected response, or digest mismatch. Credentials, new integrations and broader filesystem access are unnecessary for a public release.
3. Inspect the whole ZIP before extracting. Require exactly the 57 regular files listed below once each, with relative forward-slash paths. Reject absolute or parent paths, backslashes, symlinks, duplicate or unexpected entries, special files, malformed ZIP data, and CRC errors. Limit the ZIP to 512 KiB and total expanded content to 1 MiB. Extract only after all checks pass, using an exclusively created directory under the approved workspace with no symlinked parent components. Use exclusive file creation. On a collision preserve all existing bytes, and either use a separate fresh destination or stop. Treat a partial stage as unverified.
4. For an existing team, return to [the in-place update](#update-an-existing-team) after verification and skip the new-team steps. For a new team, read the extracted README and bootstrap guide and run the planner from the extracted kit directory. Use actual, verified environment facts for the proposal. Existing resources may block the plan until their exact identities are confirmed. The planner has no authority to provision. Continue through [plan review](#review-approve-and-verify) in the original chat. Use the verified directory as the kit location, with skill paths relative to the workspace root as shown in the [fallback examples](#manual-zip-fallback).
5. For continuation, save the release tag, asset URLs, verified ZIP and file hashes, workspace-relative kit location and plan status in a workspace-local checkpoint. In the original chat, recheck the recorded archive and file hashes before reuse. Reuse an intact kit and still-current plan. If the files cannot be verified, reacquire in a fresh directory or switch to the ZIP fallback. If the actual inventory or authority may have changed, read it back and update the proposal before any missing write. A checkpoint carries no provisioning authority.

Expected ZIP entries

```text
BOOTSTRAP.md
LICENSE
OPERATING-GUIDE.md
QUICKSTART.md
README.md
REFERENCES.md
RELEASE-NOTES.md
SECURITY.md
delivery_gate.py
docs/DELIVERY-GATE.md
docs/EVIDENCE-CHECK.md
docs/FOUNDER-GUIDE.md
docs/MODEL-AUDIT.md
docs/POLICY-CHECK.md
docs/RUN-AUDIT.md
docs/VERIFICATION.md
docs/readme/download.svg
docs/readme/start.svg
docs/readme/team.svg
enhancements/openbot/LICENSE
enhancements/openbot/LICENSING.md
enhancements/openbot/NOTICE
enhancements/openbot/README.md
enhancements/openbot/manage.py
enhancements/openbot/manifest.json
enhancements/openbot/patches/01-runtime.patch
enhancements/openbot/patches/02-tests.patch
enhancements/openbot/test.sh
evidence_check.py
model_audit.py
optional/README.md
optional/repofinch-skill-discovery/SKILL.md
optional/repofinch-skill-discovery/scripts/discover.py
optional/test_repofinch.py
plan.py
policy_check.py
release_check.py
run_audit.py
scenarios/claude.json
scenarios/codex.json
scenarios/collision.json
scenarios/custom.json
scenarios/design-first.json
scenarios/hybrid.json
scenarios/single-provider.json
scenarios/unknown.json
skills/delivery-verification/SKILL.md
skills/engineering-delivery/SKILL.md
skills/founder-routing/SKILL.md
standard.json
test_delivery_gate.py
test_evidence_check.py
test_model_audit.py
test_plan.py
test_policy_check.py
test_release_check.py
test_run_audit.py
```

## Manual ZIP fallback

1. In a direct chat, use a bootstrap agent on your eligible subscription with workspace-only access and Computer Use and Local Scripts off. Obtain the verified ZIP and its matching checksum from the same release. On macOS, place them together and run `shasum -a 256 -c tomemybots-0.5.2.zip.sha256`. Continue only if the expected ZIP reports `OK`. Apply the same archive-entry checks before extraction.
2. Extract into a new, unused folder inside **the bootstrap agent's own approved workspace**. The kit directory is the one containing `README.md`, `BOOTSTRAP.md`, `standard.json`, `plan.py`, `scenarios/`, and `skills/`. Keep them together. You can also place the verified contents directly in an empty workspace root.

   | Kit location inside the agent workspace | Planner working directory | Example `sourcePath` for skill registration |
   | --- | --- | --- |
   | `tomemybots-0.5.2/` | `tomemybots-0.5.2/` | `tomemybots-0.5.2/skills/founder-routing` |
   | Workspace root | Workspace root | `skills/founder-routing` |

   Run planner commands from the kit directory. Skill registration paths are always relative to the agent's **workspace root**, even when the planner runs in a subfolder. Use the actual folder name if it differs.

3. Existing teams now return to [the in-place update](#update-an-existing-team). For a new team, start a direct conversation with the bootstrap agent. Paste this message and fill in the goal.

   ```text
   Locate the extracted ToMeMyBots kit inside your approved workspace. Read its README.md, then follow the complete guided prompt in BOOTSTRAP.md. My goal is [describe your team goal]. Use my eligible AI subscription and show me the installation plan before making any changes.
   ```

   If the agent needs help finding the kit, give it the workspace-relative folder path. If it cannot load the instructions, paste the [complete guided prompt](BOOTSTRAP.md#complete-guided-prompt) into the same chat after confirming it can access the kit. State any approval to reuse the exact bootstrap agent as Founder Interface. Choose a short unique namespace such as `TMB` and preserve the stable role keys. For an existing setup, retain its original namespace during recovery.

## Optional RepoFinch discovery

Discovery is optional. After verifying the kit, follow the [single-agent instructions](optional/README.md#install-for-one-agent) to enable discovery separately. If the kit is in `tomemybots-0.5.2/` inside that agent’s workspace, its skill source path is `tomemybots-0.5.2/optional/repofinch-skill-discovery`. Never register the entire `optional/` directory. The offline tests do not need catalog access.

## Model presets

The filename `standard.json` and preset key `standard` are retained for compatibility. They describe the team and routing defaults. All presets share the same operating procedures.

Use an example as a template for a private environment file. Replace its objective, namespace, inventory and route facts. Example model identifiers describe expected input, not a live catalog or an entitlement check. Set unknown routes to `null` and let the planner report the blocker.

| Scenario field | Example file | Selection |
|---|---|---|
| Omit `preset` or use `"standard"` | [single-provider](scenarios/single-provider.json) | First eligible route in provider/model sort order for each role. Medium when supported, otherwise review effort manually. |
| `"codex"` | [codex](scenarios/codex.json) | `codex` / `gpt-6.3-astra` |
| `"claude"` | [claude](scenarios/claude.json) | `claude` / `claude-opus-5-5` |
| `"hybrid"` | [hybrid](scenarios/hybrid.json) | Codex primary and Claude manual backup. Both need confirmed coverage. |
| `"design-first"` | [design-first](scenarios/design-first.json) | Two visual roles use Opus 5.6. The other eight use Astra. Both routes must qualify for every new role. |
| `"custom"` | [custom](scenarios/custom.json) | Supply `custom_routes` keyed by all ten stable role keys. Each value specifies `provider`, `model` and `effort`. |

Codex, Claude and Hybrid require `high` for `architecture` and `review`, and `medium` for other new agents. An existing Founder Interface proposed for reuse keeps its own route pending identity and capability checks. Use only routes confirmed eligible without additional spend. A missing required route blocks the plan. Never change eligibility flags just to pass the checks.

For Hybrid and Design First, verify that the manual alternate can be selected without automatic switching. If unavailable, keep the proposed alternate documented and report it as unconfigured. Check scope, data access, remaining capacity and authority before an actual switch. [Manual switching rules](BOOTSTRAP.md#manual-switching)

### Design First

Use this optional preset when both subscriptions cover the work. Preview it offline with `python3 -B plan.py standard.json scenarios/design-first.json`. The example assumes ten new roles. Reusing an existing Founder Interface leaves its route unchanged.

| Role keys | Primary | Manual alternate | Effort on both |
|---|---|---|---|
| `design`, `frontend` | Claude Opus 5.6 | GPT-6.3 Astra | High |
| `architecture`, `review` | GPT-6.3 Astra | Claude Opus 5.6 | High |
| `founder-interface`, `product`, `engineering`, `backend`, `platform`, `qa` | GPT-6.3 Astra | Claude Opus 5.6 | Medium |

Confirm `claude/claude-opus-5-6` and `codex/gpt-6.3-astra` against the available routes. If either model or effort is unavailable, keep existing assignments or choose Standard with confirmed routes. Use Custom for different model identifiers and document manual alternates separately. Leave automatic fallback, paid API routing, Max and Persistent off. The planner checks supplied facts only. Read back saved profiles and use an authorized run to confirm which model actually responded.

[Working with visual changes](OPERATING-GUIDE.md#visual-changes)

## Review, approve and verify

1. Review one plan covering roles, model choices, skill registration, sections, channels, permissions, and expected writes. Include specialist startup turns and their provider route. Give explicit scoped authorization after review and complete any native approvals OpenBot shows. Wait for specialist check-ins, then verify the final inventory and placement.
2. If the turn ends after the specialists check in, resume in the original direct chat. Ask the Founder Interface to read back the saved plan, actual identities, settings, skill revisions and channel placement before any missing write. Check exact identities before reusing anything.
3. Confirm Product is under **Product** and Delivery under **Engineering** using the install's namespaced sections. If either is misplaced, use the placement and readback procedure below. Run the [acceptance exercise](OPERATING-GUIDE.md#run-the-acceptance-exercise) and save the revision or hashes, installation readback, verification evidence and terminal outcome.

Once your team is set up and verified, use the [Founder Guide](docs/FOUNDER-GUIDE.md) to give it your first assignment.

<a id="manual-fallback-and-readback"></a>

## Manifest-derived manual recovery and readback

Copy `scenarios/single-provider.json` to an approved local file such as `environment.json`. Replace the example values with the objective, unique namespace, verified routes and actual inventory. Inventory entries contain only resource kind and name. Use `null` for an unknown objective, routes or inventory, and `[]` for an inventory confirmed empty.

From the kit directory, run `python3 -B plan.py standard.json environment.json`. Review the `manual_fallback` and readback fields after resolving any blockers. When reusing the bootstrap agent, the planner reports `founder_identity_unconfirmed` because the local JSON cannot prove identity. Confirm the exact agent in OpenBot and record that human decision in the reviewed setup. Resolve any separate blockers before provisioning. In the app, create or reconcile only the approved identities. Apply the planned instructions, provider, model and permissions, then use the planned membership and lead to create channels. Register only the three core folders under `skills/` and install their exact revisions as described in the [operating guide](OPERATING-GUIDE.md#native-skills).

Channel creation and sidebar placement are separate OpenBot actions. In the desktop sidebar, right-click the channel, choose **Move to**, and select the intended section. From the approved direct setup flow, use `openbot.assign_agent_section` with the channel's returned ID in `agentId` and the intended section's ID in `sectionId`, where the tool is available. Verify with `openbot.list_sections` or the visible sidebar. The mapping is Product to Product and Delivery to Engineering. If placement is already correct, leave it alone. If no supported control is available, record placement as unresolved and preserve the channel's working membership and lead. [Desktop Move to](https://github.com/nightly-labs/openbot/blob/v0.83.0/packages/ui/src/features/sidebar/SidebarChannelContextMenu.tsx#L25-L34) · [Section support in OpenBot 0.83.0](https://github.com/nightly-labs/openbot/blob/v0.83.0/docs/architecture/agents.md#L1368-L1373)

From the kit directory, run these local examples:

```sh
python3 -B -m unittest -v test_plan
python3 -B plan.py standard.json scenarios/single-provider.json
python3 -B plan.py standard.json scenarios/codex.json
python3 -B plan.py standard.json scenarios/claude.json
python3 -B plan.py standard.json scenarios/hybrid.json
python3 -B plan.py standard.json scenarios/custom.json
python3 -B plan.py standard.json scenarios/unknown.json
python3 -B plan.py standard.json scenarios/collision.json
```

Expected exits are `0` for the tests and the first five scenarios. Both unknown and collision should exit `3`. Planner exit `0` means ready for user review; `2` means invalid input; `3` means blocked with a reviewable plan. The scenarios contain fictional provider and inventory values. For a real installation, use a sanitized snapshot of the intended target and verify conflicts before every write.
