#!/bin/bash
# Ngách 3: agent cập nhật sơ đồ class theo một commit. Thư mục làm việc = apollo ở commit C (git archive, không .git) + CHANGE.diff (git show C).
# Dùng: run_update.sh <commit> <out_dir> <scratch_dir> <apollo_repo> [model]
set -u
C=$1; OUT=$2; SCR=$3; REPO=$4; MODEL=${5:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
WORK=$(mktemp -d "$SCR/ws.XXXX"); git -C "$REPO" archive "$C" | tar -x -C "$WORK"; git -C "$REPO" show "$C" > "$WORK/CHANGE.diff"
OLD=$(python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); r=[x for k in d for x in d[k] if x['commit']==sys.argv[2]][0]
print(json.dumps({'package':'com.ctrip.framework.apollo.biz.service','classes':r['classes_before'],'edges':r['edges_before']},indent=1))" "$HERE/commits.json" "$C")
PROMPT="$(cat "$HERE/prompt_update.txt")
$OLD"
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3)
T0=$(date +%s)
(cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PROMPT") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL commit=$C diff_lines=$(wc -l < "$WORK/CHANGE.diff") date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
