#!/bin/sh
set -eu
# Run in the patched, disposable OpenBot checkout with its locked dependencies.
unset TOMEMYBOTS_PROJECT TOMEMYBOTS_CHAT_FINISH_SCOPE
bun scripts/tomemybots-guard.ts
bun scripts/tomemybots-welcome.ts
bun scripts/tomemybots-delegation.ts
for clause in '팀원에게 전달 금지' 'Sample Catalog도 함께 수정해줘.' '/local/other 확인해줘.'; do
  CLAUSE="$clause" bun scripts/tomemybots-negative.ts
done
bun scripts/plan-continuation-e2e.ts
