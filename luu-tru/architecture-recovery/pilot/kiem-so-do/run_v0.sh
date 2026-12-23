#!/bin/bash
# V0: nhờ agent kiểm sơ đồ. Claude Code headless, chỉ Read/Grep/Glob, chạy trên bản copy repo (không .git).
# Cùng cờ với B2 (../scripts/run_pilot.sh). Chỉ đưa sơ đồ (diagrams.json), không đưa nhãn.
# Dùng: run_v0.sh <repo_name> <repo_dir> <out_dir> <scratch_dir> [model]
set -u
NAME=$1; SRC=$2; OUT=$3; SCR=$4; MODEL=${5:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
WORK=$(mktemp -d "$SCR/ws.XXXX"); cp -R "$SRC"/. "$WORK"/; rm -rf "$WORK/.git"
DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" "$HERE/diagrams.json" "$NAME")
PROMPT="$(cat "$HERE/prompt_v0.txt")
$DIAG"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL mode=V0 repo=$NAME date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
