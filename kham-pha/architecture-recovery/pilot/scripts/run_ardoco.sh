#!/bin/bash
# B1/B2 trên ArDoCo. Dùng: run_ardoco.sh <code_dir> <out_dir> <B1|B2> <sad_file|-> [model]
set -u
SRC=$1; OUT=$2; MODE=$3; SAD=$4; MODEL=${5:-sonnet}
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
WORK=$(mktemp -d /private/tmp/claude-501/s/794563691079/scratchpad/ws.XXXX); cp -R "$SRC"/. "$WORK"/
PR=$(cat "$HERE/prompt_ardoco.txt"); [ "$SAD" != "-" ] && PR="$PR
$(cat "$HERE/prompt_ardoco_sad.txt")"; PR="$PR
$(cat "$HERE/prompt_ardoco_tail.txt")"
[ "$SAD" != "-" ] && PR="$PR

=== SOFTWARE ARCHITECTURE DOCUMENTATION (SAD) ===
$(cat "$SAD")
=== END SAD ==="
FLAGS=(-p --model "$MODEL" --output-format json --no-session-persistence --strict-mcp-config --setting-sources "")
T0=$(date +%s)
if [ "$MODE" = B1 ]; then
  { echo "$PR"; echo; echo "Repository content (each line prefixed by its line number):"; python3 -I "$HERE/flatten.py" "$WORK"; } \
    | (cd "$WORK" && claude "${FLAGS[@]}" --tools "") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
else
  (cd "$WORK" && claude "${FLAGS[@]}" --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$PR
The repository is in the current working directory. Explore it with your tools before answering.") > "$OUT/raw.json" 2> "$OUT/stderr.txt"
fi
echo "rc=$? seconds=$(( $(date +%s)-T0 )) model=$MODEL mode=$MODE sad=$SAD src=$SRC date=$(date -u +%FT%TZ) claude=$(claude --version)" > "$OUT/meta.txt"
rm -rf "$WORK"
