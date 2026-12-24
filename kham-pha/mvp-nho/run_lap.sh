#!/bin/bash
# Chạy MVP chế độ sinh trên 4 package của F5 × 5 lần, 4 lượt song song. Dùng: bash run_lap.sh <scratch>
S=$1; cd "$(dirname "$0")"; mkdir -p runs-lap
python3 -I -c "
import json; d=json.load(open('../tap-test/f5/inputs.json'))
for k,v in d.items():
  for r in range(1,6): print(k, v['repo_dir'], v['package'], r)" | \
xargs -P 4 -L 1 bash -c 'python3 -I archcheck.py --repo "$1" --package "$2" --out runs-lap/$0-r$3 --scratch '"$S"' > runs-lap/$0-r$3.log 2>&1; echo "$0-r$3 xong"'
