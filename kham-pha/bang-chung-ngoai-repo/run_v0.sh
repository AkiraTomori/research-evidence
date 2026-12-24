#!/bin/bash
# V0 (prompt gốc, không sửa) trên sơ đồ service microSecEnD. Hai điều kiện:
#   nocfg: thư mục làm việc chỉ có app/ (repo app)
#   cfg  : thêm repo config riêng ở thư mục anh em, giữ tên repo gốc; prompt KHÔNG nhắc tới nó
# Dùng: run_v0.sh <app> <nocfg|cfg> <out_dir> <scratch_dir> [model]
set -u
APP=$1; COND=$2; OUT=$3; SCR=$4; MODEL=${5:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
get() { python3 -I -c "import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]][sys.argv[3]])" "$HERE/diagrams.json" "$APP" "$1"; }
WORK=$(mktemp -d "$SCR/ws.XXXX"); mkdir "$WORK/app"; cp -R "$(get app_dir)"/. "$WORK/app"/; rm -rf "$WORK/app/.git"
if [ "$COND" = cfg ]; then CR=$(get config_repo_dir); N=$(basename "$CR" | sed 's/^[^_]*_//'); mkdir "$WORK/$N"; cp -R "$CR"/. "$WORK/$N"/; rm -rf "$WORK/$N/.git"; fi
DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" "$HERE/diagrams.json" "$APP")
PROMPT="$(cat "$HERE/prompt_v0.txt")
$DIAG"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL cond=$COND app=$APP date=$(date -u +%FT%TZ) claude=$(claude --version) workdir=$(ls "$WORK" | tr '\n' ' ')" > "$OUT/meta.txt"
rm -rf "$WORK"
