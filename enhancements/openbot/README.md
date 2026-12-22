# ToMeMyBots runtime · v0.4.2

[Team guide](../../README.md) · [Existing team upgrade](../../RELEASE-NOTES.md#upgrade-an-existing-team) · [License](LICENSING.md) · [Notices](NOTICE)

**For existing users.** Keep the current OpenBot app, profile and team. Follow the team upgrade guide. You do not need this directory.

**For maintainers.** This source patch targets OpenBot 0.94.1 at commit `6d70e888edf0856c87deb914bf1db5b4f2a4406f`. The changelog lists 0.94.1, but the public repository had no `v0.94.1` tag when we tested, so the helper pins the release commit. The installed app may differ from that source.

**License boundary.** This directory is covered by [PolyForm Noncommercial 1.0.0](LICENSE). Confirm eligibility before using it. Commercial projects require separate rights. Read [the licensing guide](LICENSING.md) before building or redistributing.

## What changes

A lead asks two teammates for required replies in separate `send_message` calls. The first reply arrives while the second teammate still works.

| Host | After the first reply |
| --- | --- |
| Official 0.94.1 | Runs a completion check that can answer `waiting`. If the checker answers `continue`, the lead gets another turn. |
| Patched 0.94.1 | Defers the check until no other active, unanswered request belongs to the same user request. |

Unrelated user requests, channel results and teammates that already replied keep the official behavior. The patch adds no setting, permission or approval change.

Channel handoffs were covered upstream by [PR #22486](https://github.com/openbot-hub/openbot/pull/22486). [Issue #22703](https://github.com/openbot-hub/openbot/issues/22703) describes the direct-message case.

## Known limits

- If a teammate is stopped or deleted **after** the lead has read the other reply, OpenBot starts no new turn for the lead, so the deferred check does not run. Tell the lead to finish without that teammate. The official host ends the same way when its checker answers `waiting`.
- Independent work that the lead could do between replies is checked only after the last reply.
- Two separate sends of the same text are delivered twice.
- The tests use a scripted provider. They do not measure live model behavior or the packaged desktop app.

## Maintainer verification in a disposable source tree

Use a separate OS account or VM with an empty profile, a fresh checkout and the prerequisites in the [upstream instructions](https://github.com/openbot-hub/openbot/tree/6d70e888edf0856c87deb914bf1db5b4f2a4406f). Keep this directory outside that checkout. Verify the downloaded ZIP against its matching SHA-256 file before extraction. From the directory containing this file, run the following in a POSIX shell with Git, Python 3.11+, Node and Bun available.

```sh
set -eu
addon="$PWD"
sandbox="$(mktemp -d)"
git clone --filter=blob:none --no-checkout https://github.com/openbot-hub/openbot.git "$sandbox/openbot"
cd "$sandbox/openbot"
git checkout --detach 6d70e888edf0856c87deb914bf1db5b4f2a4406f
python3 -B "$addon/manage.py" check .
python3 -B "$addon/manage.py" apply .
python3 -B "$addon/manage.py" verify .
bun install --frozen-lockfile --ignore-scripts
bun run typecheck:node
sh "$addon/test.sh"
bun run build
```

The helper checks the exact Git revision, patch digests and clean checkout before applying [runtime](patches/01-runtime.patch) and [test](patches/02-tests.patch) changes. The [manifest](manifest.json) records the expected contents of the patched files. The test script splits the upstream suite into four parts because one run exceeds the 100-agent host limit. Launching Electron requires the upstream runtime prerequisites, including any skipped installation steps. Do not point an experimental build at a live profile.

Use a clean checkout. Do not apply this patch over an earlier ToMeMyBots patch.

## Remove the patches

Stop the disposable app first. From the same checkout and shell, run the following.

```sh
python3 -B "$addon/manage.py" revert .
git status --short
```

The helper refuses to reverse modified patch targets or staged changes. Save any edits separately and use a fresh checkout if needed. Reversal restores source files only. Discard the isolated build and test profile separately. Keep the license and notices with any permitted redistribution.
