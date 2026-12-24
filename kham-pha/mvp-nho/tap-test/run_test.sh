#!/bin/bash
# Tập test MVP: 4 package × 5 lần, chế độ sinh, 4 lượt song song. Dùng: bash run_test.sh <scratch>
S=$1; cd "$(dirname "$0")"; mkdir -p runs
python3 -I -c "
import json; d=json.load(open('inputs.json'))
for k,v in d.items():
  for r in range(1,6): print(k, v['repo_dir'], v['package'], r)" | \
xargs -P 4 -L 1 bash -c 'python3 -I ../archcheck.py --repo "$1" --package "$2" --out runs/$0-r$3 --scratch '"$S"' > runs/$0-r$3.log 2>&1; echo "$0-r$3 rc=$?"'
