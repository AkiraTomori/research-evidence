#!/bin/bash
# Cơ chế chặn F4: prompt V0 gốc + sơ đồ + gợi ý điều kiện do cond_hints.py quét từ repo.
# Dùng: run_hints.sh <key apollo|mall> <repo_dir> <out_dir> <scratch_dir> [model]
set -u
KEY=$1; SRC=$2; OUT=$3; SCR=$4; MODEL=${5:-sonnet}
H=$(cd "$(dirname "$0")" && pwd); K=/Users/thaiminhhuy/docs/Research/luu-tru/architecture-recovery/pilot/kiem-so-do; mkdir -p "$OUT"
HINTS=$(python3 -I "$H/cond_hints.py" "$SRC"); echo "$HINTS" > "$OUT/hints.txt"
WORK=$(mktemp -d "$SCR/ws.XXXX"); cp -R "$SRC"/. "$WORK"/; rm -rf "$WORK/.git"
DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" "$K/diagrams.json" "$KEY")
PROMPT="$(cat "$H/prompt_v0.txt")
$DIAG

Condition hints (automatically extracted lines about profiles, feature flags and build options; they are hints, not verdicts. Use them to decide whether an edge is 'conditional'):
$HINTS"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL key=$KEY date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
