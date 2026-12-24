#!/bin/bash
# Agent sinh sơ đồ class. Cờ giống run_v0_class.sh (chỉ Read/Grep/Glob, sonnet, không MCP, không setting).
# Dùng: run_gen.sh <key> <full|arch> <out_dir> <scratch_dir> [model]
set -u
KEY=$1; MODE=$2; OUT=$3; SCR=$4; MODEL=${5:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
SRC=$(python3 -I -c "import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]]['repo_dir'])" "$HERE/inputs.json" "$KEY")
WORK=$(mktemp -d "$SCR/ws.XXXX"); cp -R "$SRC"/. "$WORK"/; rm -rf "$WORK/.git"
LIST=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(d['package']); print('\n'.join(f'{k}: {v}' for k,v in d['classes'].items()))" "$HERE/inputs.json" "$KEY")
PROMPT="$(cat "$HERE/prompt_$MODE.txt")
$LIST"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL mode=$MODE key=$KEY date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
