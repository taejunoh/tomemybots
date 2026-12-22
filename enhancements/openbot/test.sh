#!/bin/sh
set -eu
# Run in the patched, disposable OpenBot checkout with its locked dependencies.
TOMEMYBOTS_CASES=own bun scripts/plan-continuation-e2e.ts
# One full run exceeds the 100-agent host limit, so split the upstream cases.
for part in 0 1 2 3; do
  TOMEMYBOTS_CASES="$part/4" bun scripts/plan-continuation-e2e.ts
done
