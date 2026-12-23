#!/bin/bash
# V0 tổng quát: như ../run_v0.sh nhưng nhận file prompt và file sơ đồ làm tham số.
# Dùng: run_v0p.sh <prompt_file> <diagrams_json> <key> <repo_dir> <out_dir> <scratch_dir> [model]
set -u
PF=$1; DG=$2; KEY=$3; SRC=$4; OUT=$5; SCR=$6; MODEL=${7:-sonnet}
mkdir -p "$OUT"
WORK=$(mktemp -d "$SCR/ws.XXXX"); cp -R "$SRC"/. "$WORK"/; rm -rf "$WORK/.git"
DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" "$DG" "$KEY")
PROMPT="$(cat "$PF")
$DIAG"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL prompt=$(basename "$PF") key=$KEY src=$SRC date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
