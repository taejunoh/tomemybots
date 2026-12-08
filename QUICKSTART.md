# Quick Start

## Before you start

Use a fresh OpenBot workspace where you are authorized to create agents and channels. Review the [OpenBot license and provider terms](REFERENCES.md) for your intended use. The clean-room run used the locally installed OpenBot app in a separate standard macOS user account. The host bundle was verified as 0.83.0. The lab's version readback was not recorded in the exercise archive. From OpenBot's initial setup, the operator chose **Start new on this computer** and **Use my AI subscription** and connected only their existing eligible Codex subscription. The synthetic delivery exercise used Python 3.9.6 and standard-library modules. For the ToMeMyBots planner, use Python 3.11 or newer, the supported baseline for this package.

Check the Codex runtime shown in OpenBot before provisioning. In the clean-room run, OpenBot rejected Codex CLI 0.142.5 and required 0.156.0 or later. For an OpenBot-managed runtime, use **Check for updates** or **Download** where offered. For a user-managed CLI, update it using its original install method. Read back the version in OpenBot because it can select a different executable from the terminal. Model and subscription availability can vary. Keep paid API routing and fallback disabled by default. [Runtime setup and selection](https://github.com/nightly-labs/openbot/blob/v0.83.0/docs/architecture/providers.md#L415-L474)

<a id="guided-bootstrap"></a>

## URL-based Guided Bootstrap

Open a direct chat with a bootstrap agent on your eligible subscription. Give it workspace-only access and leave Computer Use and Local Scripts off. The agent needs a regular shell with HTTPS access to public GitHub, permission to write inside its own workspace, and Python 3.11 or newer for the planner.

Paste this request and add a goal if you have one.

```text
Help me set up my AI engineering team using ToMeMyBots:
https://github.com/taejunoh/tomemybots/releases/tag/v0.1.0

Follow the tagged Quick Start's acquisition instructions. Download the official ZIP and matching SHA-256 file into your approved workspace. Verify the checksum and archive contents before extracting into a new folder. Read README.md and follow BOOTSTRAP.md. Use my eligible subscription, ask only essential questions, and show me the installation plan for approval before provisioning.
```

The [official v0.1.0 OpenBot smoke test](RELEASE-NOTES.md#official-v010-openbot-smoke-test) verified anonymous HTTPS acquisition, the checksum, all 17 package files, and read-only planning in 4 minutes 11 seconds. The actual environment plan correctly blocked on existing name collisions and a separate Founder Interface identity check. No provisioning was authorized or performed. If the release or the shell is unavailable, permissions prevent a required check, or verification fails, stop acquisition and use the [manual ZIP fallback](#manual-zip-fallback) with a verified copy.

### Acquisition instructions for the bootstrap agent

Read this section from the repository at tag `v0.1.0` before downloading or extracting either asset. Use the file list below to check the ZIP.

1. Resolve the pinned `taejunoh/tomemybots` release tagged `v0.1.0`. Public GitHub release metadata is available at `https://api.github.com/repos/taejunoh/tomemybots/releases/tags/v0.1.0`. Require the published release and these two uploaded assets from it: `tomemybots-0.1.0.zip` and `tomemybots-0.1.0.zip.sha256`. Use their HTTPS download URLs from the release metadata and verify redirect destinations are GitHub release-asset hosts. Reject draft or prerelease records, source snapshots, mirrors, and substituted assets. Record the tag, asset URLs and digest.
2. Stage the downloads inside the approved workspace. Require a single valid SHA-256 record for `tomemybots-0.1.0.zip` and match it to the downloaded bytes before extraction or execution. Stop on a missing asset, unexpected response, or digest mismatch. Credentials, new integrations and broader filesystem access are unnecessary for a public release.
3. Inspect the whole ZIP before extracting. Require exactly the 17 regular files listed below once each, with relative forward-slash paths. Reject absolute or parent paths, backslashes, symlinks, duplicate or unexpected entries, special files, malformed ZIP data, and CRC errors. Limit the ZIP to 256 KiB and total expanded content to 512 KiB. Extract only after all checks pass, using an exclusively created directory under the approved workspace with no symlinked parent components. Use exclusive file creation. On a collision preserve all existing bytes, and either use a separate fresh destination or stop. Treat a partial stage as unverified.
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
plan.py
scenarios/collision.json
scenarios/single-provider.json
scenarios/unknown.json
skills/delivery-verification/SKILL.md
skills/engineering-delivery/SKILL.md
skills/founder-routing/SKILL.md
standard.json
test_plan.py
```

## Manual ZIP fallback

1. In a direct chat, use a bootstrap agent on your eligible subscription with workspace-only access and Computer Use and Local Scripts off. Obtain the verified ZIP and its matching checksum from the same release. On macOS, place them together and run `shasum -a 256 -c tomemybots-0.1.0.zip.sha256`. Continue only if the expected ZIP reports `OK`. Apply the same archive-entry checks before extraction.
2. Extract into a new, unused folder inside **the bootstrap agent's own approved workspace**. The kit directory is the one containing `README.md`, `BOOTSTRAP.md`, `standard.json`, `plan.py`, `scenarios/`, and `skills/`. Keep them together. You can also place the verified contents directly in an empty workspace root.

   | Kit location inside the agent workspace | Planner working directory | Example `sourcePath` for skill registration |
   | --- | --- | --- |
   | `tomemybots-0.1.0/` | `tomemybots-0.1.0/` | `tomemybots-0.1.0/skills/founder-routing` |
   | Workspace root | Workspace root | `skills/founder-routing` |

   Run planner commands from the kit directory. Skill registration paths are always relative to the agent's **workspace root**, even when the planner runs in a subfolder. Use the actual folder name if it differs.

3. Start a direct conversation with the bootstrap agent. Paste this message and fill in the goal.

   ```text
   Locate the extracted ToMeMyBots kit inside your approved workspace. Read its README.md, then follow the complete guided prompt in BOOTSTRAP.md. My goal is [describe your team goal]. Use my eligible AI subscription and show me the installation plan before making any changes.
   ```

   If the agent needs help finding the kit, give it the workspace-relative folder path. If it cannot load the instructions, paste the [complete guided prompt](BOOTSTRAP.md#complete-guided-prompt) into the same chat after confirming it can access the kit. State any approval to reuse the exact bootstrap agent as Founder Interface. Choose a short unique namespace such as `TMB` and preserve the stable role keys. For an existing setup, retain its original namespace during recovery.

## Review, approve and verify

1. Review one plan covering roles, model choices, skill registration, sections, channels, permissions, and expected writes. Include specialist startup turns and their provider route. Give explicit scoped authorization after review and complete any native approvals OpenBot shows. Wait for specialist check-ins, then verify the final inventory and placement.
2. If the turn ends after the specialists check in, resume in the original direct chat. Ask the Founder Interface to read back the saved plan, actual identities, settings, skill revisions and channel placement before any missing write. Check exact identities before reusing anything.
3. Confirm Product is under **Product** and Delivery under **Engineering** using the install's namespaced sections. If either is misplaced, use the placement and readback procedure below. Run the [acceptance exercise](OPERATING-GUIDE.md#run-the-acceptance-exercise) and save the revision or hashes, installation readback, verification evidence and terminal outcome.

Once your team is set up and verified, use the [Founder Guide](docs/FOUNDER-GUIDE.md) to give it your first assignment.

<a id="manual-fallback-and-readback"></a>

## Manifest-derived manual recovery and readback

Copy `scenarios/single-provider.json` to an approved local file such as `environment.json`. Replace the example values with the objective, unique namespace, verified routes and actual inventory. Inventory entries contain only resource kind and name. Use `null` for an unknown objective, routes or inventory, and `[]` for an inventory confirmed empty.

From the kit directory, run `python3 -B plan.py standard.json environment.json`. Review the `manual_fallback` and readback fields after resolving any blockers. When reusing the bootstrap agent, the planner reports `founder_identity_unconfirmed` because the local JSON cannot prove identity. Confirm the exact agent in OpenBot and record that human decision in the reviewed setup. Resolve any separate blockers before provisioning. In the app, create or reconcile only the approved identities. Apply the planned instructions, provider, model and permissions, then use the planned membership and lead to create channels. Register the bundled skill folders and install their exact revisions as described in the [operating guide](OPERATING-GUIDE.md#native-skills).

Channel creation and sidebar placement are separate OpenBot actions. In the desktop sidebar, right-click the channel, choose **Move to**, and select the intended section. From the approved direct setup flow, use `openbot.assign_agent_section` with the channel's returned ID in `agentId` and the intended section's ID in `sectionId`, where the tool is available. Verify with `openbot.list_sections` or the visible sidebar. The mapping is Product to Product and Delivery to Engineering. If placement is already correct, leave it alone. If no supported control is available, record placement as unresolved and preserve the channel's working membership and lead. [Desktop Move to](https://github.com/nightly-labs/openbot/blob/v0.83.0/packages/ui/src/features/sidebar/SidebarChannelContextMenu.tsx#L25-L34) · [Section support in OpenBot 0.83.0](https://github.com/nightly-labs/openbot/blob/v0.83.0/docs/architecture/agents.md#L1368-L1373)

From the kit directory, run these local examples:

```sh
python3 -B -m unittest -v test_plan
python3 -B plan.py standard.json scenarios/single-provider.json
python3 -B plan.py standard.json scenarios/unknown.json
python3 -B plan.py standard.json scenarios/collision.json
```

Expected exits are `0` for the tests and `0`, `3`, `3` for the scenarios. Planner exit `0` means ready for user review; `2` means invalid input; `3` means blocked with a reviewable plan. The scenarios contain fictional provider and inventory values. For a real installation, use a sanitized snapshot of the intended target and verify conflicts before every write.
