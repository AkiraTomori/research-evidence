#!/bin/bash
# 3 repo x 5 lượt, chạy song song 3 tiến trình. Dùng: bash run_all.sh <scratch>
cd "$(dirname "$0")"; S="$1"; mkdir -p runs
for k in apollo sba mall; do for r in 1 2 3 4 5; do echo "$k $r"; done; done | \
xargs -P 3 -L 1 bash -c 'python3 -I run_eval.py "$0" "$1" '"$S"' > runs/$0-r$1.log 2>&1; echo "$0-r$1 xong"'
