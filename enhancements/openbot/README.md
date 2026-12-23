# ToMeMyBots runtime · v0.4.3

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

A linked question that requests a reply keeps the delegation open. The teammate can still send its final result. An explicit final reply counts even if the sender's turn stays open.

When the lead has consumed a partial result and the last outstanding teammate stops, the host sends a blocked result for that assignment. The owner can check the missing evidence once, even if the stopped teammate is removed. This does not retry the interrupted task. A later user message in the same lane suppresses recovery of the older request.

For one plain direct assignment that expects a reply, the host reuses the original receipt while an identical assignment is queued or running. It compares the user request, sender, recipient, task lanes and trimmed text. The receipt includes `reused: true`. Give a revised assignment a distinct revision in its text. Check the original result and saved effects before an intentional retry.

Unrelated user requests and channel results retain their own completion checks. The patch adds no setting, permission or approval change.

Channel handoffs were covered upstream by [PR #22486](https://github.com/openbot-hub/openbot/pull/22486). [Issue #22703](https://github.com/openbot-hub/openbot/issues/22703) describes the direct-message case.

## Known limits

- The host still selects a teammate by agent ID when interrupting work. Follow the [replacement checks](../../OPERATING-GUIDE.md#replace-work-safely) to protect other queued assignments.
- The stop report requires a completed sibling result and a matching user request. It does not guarantee recovery after a crash, an unrelated later user message or cancellation of the whole request.
- The duplicate check excludes replies, group sends, file transfers, messaging bridges and ambiguous origins. Protect external writes at the destination. The host can deliver another assignment after completion.
- Independent work that the lead could do between replies may wait until the last reply.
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

The helper checks the exact Git revision, patch digests and clean checkout before applying [runtime](patches/01-runtime.patch) and [test](patches/02-tests.patch) changes. The [manifest](manifest.json) records the expected contents of the patched files. The test script splits the upstream suite into four parts because one run exceeds the 100-agent host limit. Each group runs in a separate temporary profile. The runner checks the combined names against all registered cases and rejects empty, repeated or missing results. The rule confirmation test identifies its own request and thread so unrelated memory reviews and task reports do not inflate turn counts. To run a single group, set `TOMEMYBOTS_CASES=own` or use a zero-based fraction such as `1/4` with `bun scripts/plan-continuation-e2e.ts`. Invalid indices and empty selections fail.

Launching Electron requires the upstream runtime prerequisites, including any skipped installation steps. Do not point an experimental build at a live profile.

Use a clean checkout. Do not apply this patch over an earlier ToMeMyBots patch.

## Remove the patches

Stop the disposable app first. From the same checkout and shell, run the following.

```sh
python3 -B "$addon/manage.py" revert .
git status --short
```

The helper refuses to reverse modified patch targets or staged changes. Save any edits separately and use a fresh checkout if needed. Reversal restores source files only. Discard the isolated build and test profile separately. Keep the license and notices with any permitted redistribution.
