# Verify what changed

Use the smallest check relevant to the request. These tools read supplied evidence offline. They do not grant approval, schedule work, change the host or require a model call.

## Continue an existing task

Update the existing private project record only when ownership or state changes. Keep one current entry. Move older release decisions under History. A compact example follows.

| Field | Example |
|---|---|
| Request and revision | Search, revision 2, build B |
| Accepted work | Search and empty state passed on build B |
| Remaining evidence | Wait for the original delegate's mobile result, assignment Q2 |
| Authorization | Local preview only, no publishing or purchases |
| Next action and stop | Match Q2 to B, accept the result once, then stop |

On resumption match the revision, pending work and approval scope before retrying. Reuse current evidence. Never copy tokens, personal paths, full transcripts or credentials. A scope change gets a new revision. [Replay events](RUN-AUDIT.md) only if reconciliation is needed. For a requested observation window, use the next five ordinary requests, one record per revision. Report coverage separately for each metric. Do not count an unknown as zero or launch extra work to fill gaps.

## Compare interface work

Start with [route evidence](MODEL-AUDIT.md). Reuse independently generated outputs when available. Keep the same starting revision, task, effort and acceptance criteria for each model. Keep the model key private until scores are recorded. Do not give either author the other result.

| Task | Observable check | Regression to watch |
|---|---|---|
| Dashboard | Compare the same data in populated, empty and error states. Check chart labels and keyboard navigation. | Missing values or stale totals |
| Mobile interaction | Filter, open a detail, expand content and return. Check touch, focus and scroll at 360 and 390 px. | A selected option or action is clipped |
| Existing design fix | Apply a scoped change. Compare unrelated routes with the original at tablet and desktop widths. | Shared selector changes a different screen |

For each case record the source revision, anonymous variant, viewport, browser, evidence link, pass count and denominator. Score hierarchy, typography, mobile usability and finish from 1 to 5 using the same reviewer. Record time, retries, intervention counts, observed input and output tokens separately. Keep failed setup attempts distinct. A replay of one design across four widths is one generation. Report missing tasks and untested devices explicitly. Use these comparisons only for an authorized design evaluation.

## Check a release

Use a trusted checkout and Python 3.11+. The explicit file list in QUICKSTART.md defines the kit. Review that list before building. Use a fresh directory outside the repository on a local volume.

```sh
python3 -B release_check.py v0.4.7 /path/to/new-kit --build
python3 -B release_check.py v0.4.7 /path/to/new-kit
```

For a published release, check out the expected commit independently. Save the GitHub release JSON and both downloaded assets. Resolve the tag to its commit, including annotated tags. Supply the two full commit IDs from independent checks.

```sh
python3 -B release_check.py v0.4.7 /path/to/downloads --metadata /path/to/release.json \
  --commit "$REVIEWED_COMMIT" --tag-commit "$RESOLVED_TAG_COMMIT"
```

The JSON result checks the supplied tag, publication status, filenames, URLs, sizes, SHA-256 digests, exact inventory and local bytes. It does not authenticate local evidence or contact GitHub. Never run a checker from an unverified download. Record the JSON result in the existing release record. Verify the rendered README, links and attachments independently, then run the tests from the verified extracted kit. Keep candidate checks and public download checks separate. Update the current README and changelog only after publication.

Optionally pass `--status-readme /path/to/status.md` with the published tag to flag a stale candidate label or missing public release link in the lead summary. This is a text check only. Omit it while preparing a candidate.
