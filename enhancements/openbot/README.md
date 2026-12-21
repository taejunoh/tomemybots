# ToMeMyBots runtime · v0.4.1

[Team guide](../../README.md) · [Existing team upgrade](../../RELEASE-NOTES.md#upgrade-an-existing-team) · [License](LICENSING.md) · [Notices](NOTICE)

**For existing users.** Keep the current OpenBot app, profile and team. Follow the team upgrade guide. This directory contains host integration code for maintainers. No second application, account server or credential transfer is part of the team upgrade.

**For maintainers.** The source patch targets OpenBot v0.93.0. On an integrated build, the main log records `ToMeMyBots v0.4.1 runtime active: scoped completion and handoff deduplication.` when the agent service starts. Check the current session and build provenance before claiming native support. An installed skill, a saved plan or a previous session log cannot establish runtime activation.

**License boundary.** This directory is covered by [PolyForm Noncommercial 1.0.0](LICENSE). Confirm eligibility before using it. Commercial projects require separate rights. Read [the licensing guide](LICENSING.md) before building or redistributing.

## What changes

| Layer | Activation | Behavior |
| --- | --- | --- |
| New teammate setup | Patched runtime | Checks for queued requests when a welcome prompt appears or work arrives. Leaves approvals and ordinary questions pending. |
| Completion and replies | Patched runtime | Checks the current direct request, later messages and outstanding replies before continuing. Rejects stale or repeated follow-up work. A status check does not count as a new assignment. |
| Duplicate handoffs | Patched runtime | Reuses a still-active, unanswered, identical eligible handoff for the same direct request, lead and recipient, even with quoting disabled. |
| Project quotation | Explicit `TOMEMYBOTS_PROJECT` configuration | Includes the current direct request in a separate block for a listed teammate. |

The patched host enables completion and duplicate checks without environment flags. A blocked action can still require a decision, authentication or **Keep working**. Mandatory platform approvals remain in force.

OpenBot v0.93.0 checks for changes of subject and keeps track of dismissed forms. The scoped checker keeps these checks. A continuation that selects an eligible item from an earlier topic is rejected when the host flags the topic change. Use a clean v0.93.0 checkout. Do not apply this patch over an earlier patch set.

## Maintainer verification in a disposable source tree

Use a separate OS account or VM with an empty profile, a fresh checkout and the prerequisites in the [pinned upstream instructions](https://github.com/openbot-hub/openbot/tree/v0.93.0). Keep this directory outside that checkout. Verify the downloaded ZIP against its matching SHA-256 file before extraction. From the directory containing this file, run the following in a POSIX shell with Git, Python 3.11+, Node and Bun available.

```sh
set -eu
addon="$PWD"
sandbox="$(mktemp -d)"
git clone --branch v0.93.0 --depth 1 https://github.com/openbot-hub/openbot.git "$sandbox/openbot"
cd "$sandbox/openbot"
python3 -B "$addon/manage.py" check .
python3 -B "$addon/manage.py" apply .
python3 -B "$addon/manage.py" verify .
bun install --frozen-lockfile --ignore-scripts
bun run typecheck:node
sh "$addon/test.sh"
bun run build
```

The helper checks the exact Git revision, patch digests and clean checkout before applying [runtime](patches/01-runtime.patch) and [test](patches/02-tests.patch) changes. The [manifest](manifest.json) records the expected contents of all 18 patched files. The tests use a simulated provider and temporary data. The build produces application bundles. Launching Electron requires the upstream runtime prerequisites, including any skipped installation steps. Do not point an experimental build at a live profile.

## Configure a disposable session

Set this variable in the process that starts the patched app. Use real **agent IDs** from the isolated profile, a trusted project name and the exact absolute root. Replace the example values. Keep the other-project catalog up to date. Use one configuration per process.

```sh
export TOMEMYBOTS_PROJECT='{"lead":"lead-id","members":["reviewer-id"],"name":"Sample Store","path":"/local/demo/store","otherProjects":["Sample Catalog"]}'
```

For example, “Review Sample Store locally. Do not deploy.” can be quoted in full to a listed reviewer when the lead requests a reply. No special prompt marker is needed. The quote is context only. Tool permissions, workspace access and approval decisions are separate.

**Privacy limits.** Enable quoting only if every listed recipient may see the full eligible request and project path. The text can persist in message history. The filter recognizes selected English and Korean patterns. It skips many ambiguous cases such as known mixed projects, explicit do-not-forward phrases, attachments and suspected secrets. It cannot detect all sensitive text or police what a model writes independently. Leave the project variable unset for private work. Never put secrets in a request.

Duplicate detection examines up to 256 recent deliveries to the recipient. Only queued, starting or running handoffs with identical text and no answer qualify. A completed run cannot suppress a later recheck. Include the candidate revision in each assignment. It does not guarantee exactly-once side effects, deduplicate paraphrases or replace service-level safeguards.

## Remove the patches

Stop the disposable app first. From the same checkout and shell, run the following.

```sh
unset TOMEMYBOTS_PROJECT
python3 -B "$addon/manage.py" revert .
git status --short
```

The helper refuses to reverse modified patch targets or staged changes. Save any edits separately and use a fresh checkout if needed. Reversal restores source files only. Discard the isolated build and test profile separately. Keep the license and notices with any permitted redistribution.
