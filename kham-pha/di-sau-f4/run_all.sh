#!/bin/bash
# F4 bước 3: V0 prompt gốc (không sửa), 2 sơ đồ × 5 lần. Dùng: run_all.sh <scratch_dir>
set -u
SCR=$1; H=$(cd "$(dirname "$0")" && pwd)
for r in 1 2 3 4 5; do for k in apollo sba; do
  repo=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['repo'])" $H/inputs.json $k)
  [ -s $H/runs/$k-r$r/raw.json ] || $H/run_v0p.sh $H/prompt_v0.txt $H/diagrams.json $k "$repo" $H/runs/$k-r$r $SCR &
done; done; wait
