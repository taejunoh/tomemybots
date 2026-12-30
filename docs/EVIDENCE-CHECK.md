# Review a change against a baseline

Use these optional local checks on previously authorized observations. Both examples are synthetic. The tool reads JSON from stdin and makes no model calls. Exit 0 means ready for human review, 1 means hold or inconclusive, and 2 means malformed input. No result authorizes a write, model switch, rollout or deployment.

## Compare one skill change

Freeze the case set, controls, time and cost limits, pass criteria and exclusions before generating answers. Include at least one ordinary task where the skill should add no work. Compare one change at a time. For a rule removal, use the shorter version as the candidate and include the original failure case. Retain the current rule without demonstrated benefit. A win could be less work at unchanged quality.

Use separate clean contexts and the same task inputs, starting revision, effort, tools and budget. Keep both answers and author identities hidden from the other builder. Score each against the same acceptance tests. Ask independent reviewers to compare the anonymized answers in both orders without seeing the key or earlier votes. Keep the mapping private. Do not use the builder as its own judge.

```sh
python3 -B evidence_check.py --pairs <<'JSON'
{
  "kind":"skill", "baseline":"old", "candidate":"new", "models":["M","M"],
  "independent":true, "blinded":true, "matched":true,
  "cases":{
    "pending":{"control":false,"a":false,"b":true,"ab":"right","ba":"left"},
    "copy":{"control":true,"a":true,"b":true,"ab":"tie","ba":"tie"}
  }
}
JSON
```

A is the baseline, B the candidate. Keys identify distinct cases. For each, record pass, fail or missing evidence as true, false or null. In AB order the left answer is A. In BA order it is B. Use left, right, tie or unknown for each vote. A regression or two failures blocks adoption. Missing evidence, an order conflict, an unmet protocol flag, a missing control or no task win leaves the change inconclusive. Retest a revised candidate on fresh cases. Keep independent repetitions separate from replay. This input is a reviewer attestation, not a raw transcript or a proof of blinding.

For an optional high-risk comparison only, set kind to model, use two distinct observed model aliases and keep the instructions identical. Confirm the [actual routes](MODEL-AUDIT.md) and keep the same independent review, acceptance and authority checks. Do not infer model quality from a single case or launch extra calls to complete a missing pair.

## Check time and peak memory

Set limits before measurement. Supply exact build identifiers and one conditions alias covering the same machine, workload, fixtures, warmup, tools and resource limits. Use fresh measurements in A, B, B, A order. Never relabel old timings as a new run.

```sh
python3 -B evidence_check.py --abba <<'JSON'
{
  "baseline":"build1", "candidate":"build2",
  "limits_pct":{"ms":5,"mib":3}, "noise_pct":5,
  "runs":[
    {"build":"build1","conditions":"C","ms":100,"mib":200},
    {"build":"build2","conditions":"C","ms":93,"mib":200},
    {"build":"build2","conditions":"C","ms":94,"mib":201},
    {"build":"build1","conditions":"C","ms":101,"mib":200}
  ]
}
JSON
```

Use positive whole milliseconds and peak MiB. Each threshold is a whole percentage from 0 to 100. Compare the two means per metric before rounding. A positive change is slower or larger. If the spread within either build exceeds the noise allowance relative to the smaller reading, repeat the block within budget or leave it inconclusive. A stable regression beyond either limit blocks review even if the other metric is noisy. A single block only screens for regressions in the measured workload.
