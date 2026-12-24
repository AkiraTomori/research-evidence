#!/bin/bash
set -u
R=/Users/thaiminhhuy/docs/Research; SCR=$1; H=$R/kham-pha/chan-f3-f5; B=$R/kham-pha/bang-chung-ngoai-repo
K=$R/luu-tru/architecture-recovery/pilot/kiem-so-do; S2=/private/tmp/claude-501/s/204832710770/scratchpad/repos
mkdir -p $H/runs/f3u $H/runs/f4h $H/runs/f5v
# F3 (b): như run_v0.sh của bang-chung-ngoai-repo, điều kiện nocfg, nhưng prompt có 'unknown'
f3u() { a=$1; out=$2; mkdir -p $out
  WORK=$(mktemp -d "$SCR/ws.XXXX"); mkdir "$WORK/app"; src=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['app_dir'])" $B/diagrams.json $a)
  cp -R "$src"/. "$WORK/app"/; rm -rf "$WORK/app/.git"
  DIAG=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1]))[sys.argv[2]]; print(json.dumps({'components':d['components'],'edges':d['edges']},indent=1))" $B/diagrams.json $a)
  (cd "$WORK" && claude -p --model sonnet --output-format json --no-session-persistence --strict-mcp-config --setting-sources "" --max-budget-usd 3 --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" -- "$(cat $H/prompt_v0_unknown.txt)
$DIAG") > $out/raw.json 2> $out/stderr.txt; echo "rc=$? app=$a date=$(date -u +%FT%TZ) claude=$(claude --version)" > $out/meta.txt; rm -rf "$WORK"; }
for r in 1 2 3 4 5; do for a in $(python3 -I -c "import json;print(' '.join(json.load(open('$B/labels.json'))))"); do f3u $a $H/runs/f3u/$a-r$r & done; [ $r = 2 ] || [ $r = 4 ] && wait; done
for r in 1 2 3 4 5; do for k in apollo mall; do $H/run_hints.sh $k $S2/$k $H/runs/f4h/$k-r$r $SCR & done; done
for n in $(python3 -I -c "import json;print(' '.join(json.load(open('$H/f5_diagrams.json'))))"); do
  k=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['key'])" $H/f5_diagrams.json $n)
  src=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['repo_dir'])" $R/kham-pha/sinh-so-do-class/inputs.json $k)
  $K/bon-cho-ho/run_v0p.sh $K/prompt_v0.txt $H/f5_diagrams.json $n "$src" $H/runs/f5v/$n $SCR &
done
wait
