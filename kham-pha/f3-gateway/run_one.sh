#!/bin/bash
# Như bang-chung-ngoai-repo/run_v0.sh (cùng cờ), điều kiện cfg: app/ + repo config riêng (nếu có) ở thư mục anh em.
# Dùng: run_one.sh <app> <base|impl> <out_dir> <scratch_dir>
set -u
APP=$1; P=$2; OUT=$3; SCR=$4; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
get() { python3 -I -c "import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]][sys.argv[3]])" "$HERE/inputs.json" "$APP" "$1"; }
WORK=$(mktemp -d "$SCR/ws.XXXX"); mkdir "$WORK/app"; cp -R "$(get app_dir)"/. "$WORK/app"/; rm -rf "$WORK/app/.git"
CR=$(get config_repo_dir); if [ -n "$CR" ]; then N=$(basename "$CR" | sed 's/^[^_]*_//'); mkdir "$WORK/$N"; cp -R "$CR"/. "$WORK/$N"/; rm -rf "$WORK/$N/.git"; fi
PF=$HERE/prompt_v0.txt; [ "$P" = impl ] && PF=$HERE/prompt_v0_implicit.txt
DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" "$HERE/inputs.json" "$APP")
FLAGS=(-p --model sonnet --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$(cat "$PF")
$DIAG") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) prompt=$P app=$APP date=$(date -u +%FT%TZ) claude=$(claude --version) workdir=$(ls "$WORK" | tr '\n' ' ')" > "$OUT/meta.txt"
rm -rf "$WORK"
