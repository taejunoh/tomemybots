# ToMeMyBots runtime · v0.5.2

[Team guide](../../README.md) · [Existing team upgrade](../../RELEASE-NOTES.md#upgrade-an-existing-team) · [License](LICENSING.md) · [Notices](NOTICE)

**For existing users.** Keep the current OpenBot app, profile and team. Follow the team upgrade guide. You do not need this directory.

**For maintainers.** This source patch targets OpenBot 0.98.1 at commit `1965d95f88ef7f734eebad4b3f8a8f84713027f1`. The pin matches the [official tag](https://github.com/openbot-hub/openbot/tree/v0.98.1). The installed app may differ from that source.

**License boundary.** This directory is covered by [PolyForm Noncommercial 1.0.0](LICENSE). Confirm eligibility before using it. Commercial projects require separate rights. Read [the licensing guide](LICENSING.md) before building or redistributing.

## What stays native

OpenBot 0.98.1 selects the [finish-check model](https://github.com/openbot-hub/openbot/pull/46377), handles [concurrent Codex startup](https://github.com/openbot-hub/openbot/pull/46294) and refreshes [Claude instructions after compaction](https://github.com/openbot-hub/openbot/pull/46402). The direct-reply guard decides when a check can start. It does not select a provider or account.

Keep [queued reply hints](https://github.com/openbot-hub/openbot/pull/40773) and [nested handoffs](https://github.com/openbot-hub/openbot/pull/41625). When an assignment passes through another agent, the host owns its return path and failure receipt. Stop recovery excludes these forwarded reports and answers. Use a clean source checkout when moving from an older patch.

OpenBot 0.98.1 also keeps the [evidence-aware completion check](https://github.com/openbot-hub/openbot/pull/42691), [local script completion reporting](https://github.com/openbot-hub/openbot/pull/42756) and [multi-run workflow support](https://github.com/openbot-hub/openbot/pull/42801). Start from the pinned 0.98.1 source.

Use the native handling of [promise-only replies](https://github.com/openbot-hub/openbot/pull/43477), [queue cancellation](https://github.com/openbot-hub/openbot/pull/43117) and [separate thread stops](https://github.com/openbot-hub/openbot/pull/45641). The patch filters the host indexes by the original user delivery. A notice about usage limits keeps the request open. Model delegation has a separate lifecycle.

## What changes

A lead asks two teammates for required replies in separate `send_message` calls. The first reply arrives while the second teammate still works. The lead has no open plan steps.

| Host | After the first reply |
| --- | --- |
| Official 0.98.1 | Runs a completion check that can answer `waiting`. If the checker answers `continue`, the lead gets another turn. |
| Patched 0.98.1 | Defers the check until no other active, unanswered request belongs to the same user request. |

With open plan steps the official continuation logic stays in control. A linked question that requests a reply keeps the delegation open. The teammate can still send its final result. An explicit final reply counts even if the sender's turn stays open.

When the lead has consumed a partial result and the last outstanding teammate stops, the host sends a blocked result for that assignment. The owner can check the missing evidence once, even if the stopped teammate is removed. This does not retry the interrupted task. A later user message in the same lane suppresses recovery of the older request.

OpenBot now handles identical same-turn sends through its own [tool receipt logic](https://github.com/openbot-hub/openbot/blob/v0.98.1/src/backend/agent/tool-call-idempotency.ts). The patch checks only a later turn consuming a single teammate reply. It reuses the receipt for an outstanding plain direct assignment with the same user request, sender, lane, recipient and trimmed text. A revised task, a new user request or completed work may be sent again. Check the original receipt and saved effects before retrying.

Unrelated user requests and channel results retain their own completion checks. The patch adds no setting, permission or approval change.

Channel handoffs were covered upstream by [PR #22486](https://github.com/openbot-hub/openbot/pull/22486). [Issue #22703](https://github.com/openbot-hub/openbot/issues/22703) describes the direct-message case.

## Known limits

- Interruption by agent ID can also stop separate threads started by the caller. Follow the [replacement checks](../../OPERATING-GUIDE.md#replace-work-safely) to protect other queued assignments.
- The stop report requires a completed sibling result and a matching user request. It does not guarantee recovery after a crash, an unrelated later user message or cancellation of the whole request.
- There is no general cross-turn guarantee. Mixed inputs, groups, replies, attachments, new threads and messaging bridges are outside the replay guard. Protect external writes at the destination.
- Independent work that the lead could do between replies may wait until the last reply.
- The tests use a scripted provider. They do not measure live model behavior or the packaged desktop app.

## Maintainer verification in a disposable source tree

Use a separate OS account or VM with an empty profile, a fresh checkout and the prerequisites in the [upstream instructions](https://github.com/openbot-hub/openbot/tree/1965d95f88ef7f734eebad4b3f8a8f84713027f1). Keep this directory outside that checkout. Verify the downloaded ZIP against its matching SHA-256 file before extraction. From the directory containing this file, run the following in a POSIX shell with Git, Python 3.11+, Node and Bun available.

```sh
set -eu
addon="$PWD"
sandbox="$(mktemp -d)"
git clone --filter=blob:none --no-checkout https://github.com/openbot-hub/openbot.git "$sandbox/openbot"
cd "$sandbox/openbot"
git checkout --detach 1965d95f88ef7f734eebad4b3f8a8f84713027f1
python3 -B "$addon/manage.py" check .
python3 -B "$addon/manage.py" apply .
python3 -B "$addon/manage.py" verify .
bun install --frozen-lockfile --ignore-scripts
bun run typecheck:node
sh "$addon/test.sh"
bun run build
```

The helper checks the exact Git revision, patch digests and clean checkout before applying [runtime](patches/01-runtime.patch) and [test](patches/02-tests.patch) changes. The [manifest](manifest.json) records the expected contents of the patched files. The runner uses eight native one-based shards, two isolated upstream fixtures (voice and restart) and a separate team suite, each in a fresh temporary profile. It compares the combined names with every registered case and rejects missing, repeated or empty results. To run one group, use `bun scripts/plan-continuation-e2e.ts --team-only` or `TOMEMYBOTS_PROFILE=batch bun scripts/plan-continuation-e2e.ts --shard=1/8`. Unset the obsolete `TOMEMYBOTS_CASES` variable first.

Launching Electron requires the upstream runtime prerequisites, including any skipped installation steps. Do not point an experimental build at a live profile.

Use a clean checkout. Do not apply this patch over an earlier ToMeMyBots patch.

## Remove the patches

Stop the disposable app first. From the same checkout and shell, run the following.

```sh
python3 -B "$addon/manage.py" revert .
git status --short
```

The helper refuses to reverse modified patch targets or staged changes. Save any edits separately and use a fresh checkout if needed. Reversal restores source files only. Discard the isolated build and test profile separately. Keep the license and notices with any permitted redistribution.
