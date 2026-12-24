#!/bin/bash
# Dùng: bash run_all.sh <scratch>
cd "$(dirname "$0")"; S="$1"
( for p in mediastore teastore; do for r in 1 2 3 4 5; do echo "verify $p $r"; done; for r in 1 2 3; do echo "extract $p $r"; done; done ) | \
xargs -P 4 -L 1 bash -c 'python3 -I run.py "$0" "$1" "$2" '"$S"
