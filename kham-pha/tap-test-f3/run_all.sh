#!/bin/bash
# 8 app × 3 điều kiện × 5 lần; mỗi đợt 8 lần song song. Dùng: run_all.sh <scratch_dir>
set -u
SCR=$1; H=$(cd "$(dirname "$0")" && pwd)
APPS=$(python3 -I -c "import json;print(' '.join(json.load(open('$H/diagrams.json'))))")
for r in 1 2 3 4 5; do for c in nocfg cfg unk; do
  for a in $APPS; do [ -s $H/runs/$c-$a-r$r/raw.json ] || $H/run_f3.sh $a $c $H/runs/$c-$a-r$r $SCR & done; wait
done; done
