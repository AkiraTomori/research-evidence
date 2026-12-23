#!/bin/bash
# Chạy B1 (LLM trực tiếp, không tool, code làm phẳng trong prompt) và B2 (tác tử đơn Claude Code, chỉ Read/Grep/Glob).
# Dùng: run_pilot.sh <repo_src_dir> <out_dir> <B1|B2> [model]
set -u
SRC=$1; OUT=$2; MODE=$3; MODEL=${4:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
WORK=$(mktemp -d /private/tmp/claude-501/s/794563691079/scratchpad/ws.XXXX); cp -R "$SRC"/. "$WORK"/; rm -rf "$WORK/.git"
COMMON=$(cat "$HERE/prompt_common.txt")
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "")
T0=$(date +%s)
if [ "$MODE" = B1 ]; then
  { echo "$COMMON"; echo; echo "Repository content (each line prefixed by its line number):"; python3 -I "$HERE/flatten.py" "$WORK"; } \
    | (cd "$WORK" && claude "${FLAGS[@]}" --tools "") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
else
  (cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- \
     "$COMMON
The repository is in the current working directory. Explore it with your tools before answering.") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
fi
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL mode=$MODE src=$SRC date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
