# Quick Start

## Before you start

This guide installs **Standard**. Use the GitHub instructions after v0.3.0 is published. Until then, [preview the plan offline](README.md#preview-a-plan-offline) from a reviewed local copy. Keep the Enhanced patch bundle out of Guided Bootstrap.

Use Python 3.11 or newer and a fresh OpenBot workspace where you can create agents and channels. Check the runtime and model access shown inside OpenBot for your chosen [preset](#model-presets). Keep paid routing and automatic fallback off. Review the [platform and provider terms](REFERENCES.md).

Already have a team? Follow the [upgrade guide](RELEASE-NOTES.md#upgrade-an-existing-team) to compare instructions and preserve existing identities.

<a id="guided-bootstrap"></a>

## URL-based Guided Bootstrap

Open a direct chat with a bootstrap agent on your eligible subscription. Give it workspace-only access and leave Computer Use and Local Scripts off. The agent needs a regular shell with HTTPS access to public GitHub, permission to write inside its own workspace, and Python 3.11 or newer for the planner.

Paste this request and optionally add your goal and preferred preset. Standard works with one eligible subscription.

```text
Help me set up my AI engineering team using ToMeMyBots:
https://github.com/taejunoh/tomemybots/releases/tag/v0.3.0

Follow the tagged Quick Start's acquisition instructions. Download the Standard ZIP and matching SHA-256 file into your approved workspace. Verify the checksum and archive contents before extracting into a new folder. Read README.md and follow BOOTSTRAP.md. Use my eligible subscription, ask only essential questions, and show me the installation plan for approval before provisioning.
```

The installation kit includes the Founder Guide, seven example scenarios and [optional RepoFinch discovery](optional/README.md). Standard setup leaves RepoFinch disabled and makes no catalog requests. If the release or the shell is unavailable, permissions prevent a required check, or verification fails, stop acquisition and use the [manual ZIP fallback](#manual-zip-fallback) with a verified copy.

### Acquisition instructions for the bootstrap agent

Read this section from the repository at tag `v0.3.0` before downloading or extracting either asset. Use the file list below to check the ZIP.

1. Resolve the pinned `taejunoh/tomemybots` release tagged `v0.3.0`. Public GitHub release metadata is available at `https://api.github.com/repos/taejunoh/tomemybots/releases/tags/v0.3.0`. Require the published release and these two uploaded assets from it: `tomemybots-0.3.0.zip` and `tomemybots-0.3.0.zip.sha256`. Use their HTTPS download URLs from the release metadata and verify redirect destinations are GitHub release-asset hosts. Reject draft or prerelease records, source snapshots, mirrors, and substituted assets. Record the tag, asset URLs and digest.
2. Stage the downloads inside the approved workspace. Require a single valid SHA-256 record for `tomemybots-0.3.0.zip` and match it to the downloaded bytes before extraction or execution. Stop on a missing asset, unexpected response, or digest mismatch. Credentials, new integrations and broader filesystem access are unnecessary for a public release.
3. Inspect the whole ZIP before extracting. Require exactly the 29 regular files listed below once each, with relative forward-slash paths. Reject absolute or parent paths, backslashes, symlinks, duplicate or unexpected entries, special files, malformed ZIP data, and CRC errors. Limit the ZIP to 256 KiB and total expanded content to 512 KiB. Extract only after all checks pass, using an exclusively created directory under the approved workspace with no symlinked parent components. Use exclusive file creation. On a collision preserve all existing bytes, and either use a separate fresh destination or stop. Treat a partial stage as unverified.
4. Read the extracted README and bootstrap guide and run the planner from the extracted kit directory. Use actual, verified environment facts for the proposal. Existing resources may block the plan until their exact identities are confirmed. The planner has no authority to provision. Continue through [plan review](#review-approve-and-verify) in the original chat. Use the verified directory as the kit location, with skill paths relative to the workspace root as shown in the [fallback examples](#manual-zip-fallback).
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
docs/FOUNDER-GUIDE.md
docs/readme/download.svg
docs/readme/start.svg
docs/readme/team.svg
optional/README.md
optional/repofinch-skill-discovery/SKILL.md
optional/repofinch-skill-discovery/scripts/discover.py
optional/test_repofinch.py
plan.py
scenarios/claude.json
scenarios/codex.json
scenarios/collision.json
scenarios/custom.json
scenarios/hybrid.json
scenarios/single-provider.json
scenarios/unknown.json
skills/delivery-verification/SKILL.md
skills/engineering-delivery/SKILL.md
skills/founder-routing/SKILL.md
standard.json
test_plan.py
```

## Manual ZIP fallback

1. In a direct chat, use a bootstrap agent on your eligible subscription with workspace-only access and Computer Use and Local Scripts off. Obtain the verified ZIP and its matching checksum from the same release. On macOS, place them together and run `shasum -a 256 -c tomemybots-0.3.0.zip.sha256`. Continue only if the expected ZIP reports `OK`. Apply the same archive-entry checks before extraction.
2. Extract into a new, unused folder inside **the bootstrap agent's own approved workspace**. The kit directory is the one containing `README.md`, `BOOTSTRAP.md`, `standard.json`, `plan.py`, `scenarios/`, and `skills/`. Keep them together. You can also place the verified contents directly in an empty workspace root.

   | Kit location inside the agent workspace | Planner working directory | Example `sourcePath` for skill registration |
   | --- | --- | --- |
   | `tomemybots-0.3.0/` | `tomemybots-0.3.0/` | `tomemybots-0.3.0/skills/founder-routing` |
   | Workspace root | Workspace root | `skills/founder-routing` |

   Run planner commands from the kit directory. Skill registration paths are always relative to the agent's **workspace root**, even when the planner runs in a subfolder. Use the actual folder name if it differs.

3. Start a direct conversation with the bootstrap agent. Paste this message and fill in the goal.

   ```text
   Locate the extracted ToMeMyBots kit inside your approved workspace. Read its README.md, then follow the complete guided prompt in BOOTSTRAP.md. My goal is [describe your team goal]. Use my eligible AI subscription and show me the installation plan before making any changes.
   ```

   If the agent needs help finding the kit, give it the workspace-relative folder path. If it cannot load the instructions, paste the [complete guided prompt](BOOTSTRAP.md#complete-guided-prompt) into the same chat after confirming it can access the kit. State any approval to reuse the exact bootstrap agent as Founder Interface. Choose a short unique namespace such as `TMB` and preserve the stable role keys. For an existing setup, retain its original namespace during recovery.

## Optional RepoFinch discovery

Skip this section for a standard setup. After verifying the kit, follow the [single-agent instructions](optional/README.md#install-for-one-agent) to enable discovery separately. If the kit is in `tomemybots-0.3.0/` inside that agent’s workspace, its skill source path is `tomemybots-0.3.0/optional/repofinch-skill-discovery`. Never register the entire `optional/` directory. The offline tests do not need catalog access.

## Model presets

Use an example as a template for a private environment file. Replace its objective, namespace, inventory and route facts. Example model identifiers describe expected input, not a live catalog or an entitlement check. Set unknown routes to `null` and let the planner report the blocker.

| Scenario field | Example file | Selection |
|---|---|---|
| Omit `preset` or use `"standard"` | [single-provider](scenarios/single-provider.json) | First eligible route in provider/model sort order for each role. Medium when supported, otherwise review effort manually. |
| `"codex"` | [codex](scenarios/codex.json) | `codex` / `gpt-6.3-astra` |
| `"claude"` | [claude](scenarios/claude.json) | `claude` / `claude-opus-5-5` |
| `"hybrid"` | [hybrid](scenarios/hybrid.json) | Codex primary and Claude manual backup. Both need confirmed coverage. |
| `"custom"` | [custom](scenarios/custom.json) | Supply `custom_routes` keyed by all ten stable role keys. Each value specifies `provider`, `model` and `effort`. |

Codex, Claude and Hybrid require `high` for `architecture` and `review`, and `medium` for other new agents. An existing Founder Interface proposed for reuse keeps its own route pending identity and capability checks. Use only routes confirmed eligible without additional spend. A missing required route blocks the plan. Never change eligibility flags just to pass the checks.

For Hybrid, verify that the manual alternate can be selected without automatic switching. If unavailable, keep the proposed alternate documented and report it as unconfigured. Check scope, data access, remaining capacity and authority before an actual switch. [Manual switching rules](BOOTSTRAP.md#manual-switching)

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
