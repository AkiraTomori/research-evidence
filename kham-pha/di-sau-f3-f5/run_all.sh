#!/bin/bash
# Chạy F3, F4, F5 bằng đúng runner và đầu vào đã đóng băng của các thí nghiệm gốc (không sửa).
set -u
R=/Users/thaiminhhuy/docs/Research; SCR=$1; H=$R/kham-pha/di-sau-f3-f5; K=$R/luu-tru/architecture-recovery/pilot/kiem-so-do
S2=/private/tmp/claude-501/s/204832710770/scratchpad/repos
B=$R/kham-pha/bang-chung-ngoai-repo; G=$R/kham-pha/sinh-so-do-class
mkdir -p $H/runs/f3 $H/runs/f4 $H/runs/f5
for r in 2 3 4 5; do
  for a in $(python3 -I -c "import json;print(' '.join(json.load(open('$B/labels.json'))))"); do
    for c in nocfg cfg; do $B/run_v0.sh $a $c $H/runs/f3/$c-$a-r$r $SCR & done
  done; wait
done
for r in 4 5; do for k in apollo mall; do $K/bon-cho-ho/run_v0p.sh $K/prompt_v0.txt $K/diagrams.json $k $S2/$k $H/runs/f4/$k-goc-r$r $SCR & done; done
for r in 2 3 4 5; do for k in apollo mall; do $K/bon-cho-ho/run_v0p.sh $K/bon-cho-ho/prompt_v0_build.txt $K/diagrams.json $k $S2/$k $H/runs/f4/$k-build-r$r $SCR & done; done
for r in 2 3 4 5; do for k in maven0 maven1 apollo jabref; do $G/run_gen.sh $k arch $H/runs/f5/$k-r$r $SCR & done; done
wait
