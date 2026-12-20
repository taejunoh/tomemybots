# ToMeMyBots Enhanced · v0.3.0

**Optional source patches for OpenBot v0.92.0** · [License](LICENSING.md) · [Notices](NOTICE) · [Standard kit](https://github.com/taejunoh/tomemybots/tree/v0.3.0)

Use [Standard](https://github.com/taejunoh/tomemybots/releases/tag/v0.3.0) for the ten roles, planner and skills. This add-on changes host behavior in a separate source checkout. It contains no desktop executable, account server, credentials, model subscription or installer for an existing profile.

**License boundary.** This directory is covered by [PolyForm Noncommercial 1.0.0](LICENSE). Confirm eligibility before using it. Commercial projects require separate rights. Read [the licensing guide](LICENSING.md) before building or redistributing.

## What changes

| Layer | Activation | Behavior |
| --- | --- | --- |
| New teammate setup | Patched runtime | Checks for queued requests when a welcome prompt appears or work arrives. Leaves approvals and ordinary questions pending. |
| Completion and replies | Set `TOMEMYBOTS_CHAT_FINISH_SCOPE=1` | Checks the current direct request, later messages and outstanding replies before continuing. Rejects stale or repeated follow-up work. A status check does not count as a new assignment. |
| Quoting and duplicate suppression | Set `TOMEMYBOTS_PROJECT` | Adds a separate quote for an eligible direct handoff to a listed teammate. Reuses an identical eligible request from the same lead to the same recipient under the same user request. |

The two environment settings are independent and default to unset. Applying the patches also changes shared scheduling, reply and welcome handling. Unsetting both variables does **not** uninstall Enhanced. A blocked action can still require a decision, authentication or **Keep working**. Mandatory platform approvals remain in force.

## Try it in isolation

Use a separate OS account or VM with an empty profile, a fresh checkout and the prerequisites in the [pinned upstream instructions](https://github.com/openbot-hub/openbot/tree/v0.92.0). Keep this directory outside that checkout. Verify the downloaded ZIP against its matching SHA-256 file before extraction. From the extracted directory containing this file, run the following in a POSIX shell with Git, Python 3.11+, Node and Bun available.

```sh
set -eu
addon="$PWD"
sandbox="$(mktemp -d)"
git clone --branch v0.92.0 --depth 1 https://github.com/openbot-hub/openbot.git "$sandbox/openbot"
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

Set these variables in the process that starts the patched app. Use real **agent IDs** from the isolated profile, a trusted project name and the exact absolute root. Replace the example values. Keep the other-project catalog up to date. Use one configuration per process.

```sh
export TOMEMYBOTS_CHAT_FINISH_SCOPE=1
export TOMEMYBOTS_PROJECT='{"lead":"lead-id","members":["reviewer-id"],"name":"Sample Store","path":"/local/demo/store","otherProjects":["Sample Catalog"]}'
```

For example, “Review Sample Store locally. Do not deploy.” can be quoted in full to a listed reviewer when the lead requests a reply. No special prompt marker is needed. The quote is context only. Tool permissions, workspace access and approval decisions are separate.

**Privacy limits.** Enable quoting only if every listed recipient may see the full eligible request and project path. The text can persist in message history. The filter recognizes selected English and Korean patterns. It skips many ambiguous cases such as known mixed projects, explicit do-not-forward phrases, attachments and suspected secrets. It cannot detect all sensitive text or police what a model writes independently. Leave the project variable unset for private work. Never put secrets in a request.

Duplicate detection examines up to 256 recent deliveries to the recipient. It is scoped to eligible handoffs with matching content. It does not guarantee exactly-once side effects, deduplicate paraphrases or replace service-level safeguards.

## Remove the patches

Stop the disposable app first. From the same checkout and shell, run the following.

```sh
unset TOMEMYBOTS_CHAT_FINISH_SCOPE TOMEMYBOTS_PROJECT
python3 -B "$addon/manage.py" revert .
git status --short
```

The helper refuses to reverse modified patch targets or staged changes. Save any edits separately and use a fresh checkout if needed. Reversal restores source files only. Discard the isolated build and test profile separately. Keep the license and notices with any permitted redistribution.
