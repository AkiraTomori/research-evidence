#!/bin/bash
# 11 app × 2 prompt × 5 lần. Dùng: run_all.sh <scratch_dir>
set -u
SCR=$1; H=$(cd "$(dirname "$0")" && pwd); APPS=$(python3 -I -c "import json;print(' '.join(json.load(open('$H/inputs.json'))))")
for r in 1 2 3 4 5; do for p in base impl; do
  for a in $APPS; do [ -s $H/runs/$p-$a-r$r/raw.json ] || $H/run_one.sh $a $p $H/runs/$p-$a-r$r $SCR & done; wait
done; done
