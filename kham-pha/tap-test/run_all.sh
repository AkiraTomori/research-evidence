#!/bin/bash
# Tập test. Dùng: run_all.sh <scratch_dir> <bước: f12 | rerun | gen | g2>
# Mọi script và prompt được chép nguyên từ tập dev (xem PREREG.md, prereg_sha256.txt).
set -u
SCR=$1; STEP=$2; H=$(cd "$(dirname "$0")" && pwd); A=$H/f12; B=$H/f5
repo() { python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['$2'])" "$1" "$3"; }
case $STEP in
f12)  # 4 sơ đồ × 5 lần, V0 prompt gốc
  for r in 1 2 3 4 5; do for k in apollo_t jabref_t maven_t sba_t; do
    [ -f $A/runs/$k-r$r/raw.json ] || $A/run_v0p.sh $A/prompt_v0.txt $A/diagrams.json $k "$(repo $A/inputs.json repo $k)" $A/runs/$k-r$r $SCR &
  done; wait; done ;;
rerun)  # P2: chạy lại có chọn lọc, quan hệ có cờ theo guard.py (đã đóng băng)
  (cd $A && python3 -I guard.py flag)
  for n in $(python3 -I -c "import json;print(' '.join(json.load(open('$A/rerun_inputs.json'))))"); do
    k=$(repo $A/rerun_inputs.json key $n)
    $A/run_v0p.sh $A/prompt_v0.txt $A/rerun_inputs.json $n "$(repo $A/inputs.json repo $k)" $A/runs_rerun/$n $SCR &
  done; wait ;;
gen)  # F5: agent sinh sơ đồ cho tài liệu, 4 package × 5 lần
  for r in 1 2 3 4 5; do for k in jabref5 maven5 apollo5 sba5; do
    [ -f $B/runs/arch-$k-r$r/raw.json ] || $B/run_gen.sh $k arch $B/runs/arch-$k-r$r $SCR &
  done; wait; done ;;
g2)  # G2: V0 kiểm lại từng sơ đồ đã sinh
  (cd $B && python3 -I make_check.py)
  for n in $(python3 -I -c "import json;print(' '.join(json.load(open('$B/check_diagrams.json'))))"); do
    k=$(repo $B/check_diagrams.json key $n)
    $A/run_v0p.sh $A/prompt_v0.txt $B/check_diagrams.json $n "$(repo $B/inputs.json repo_dir $k)" $B/runs_g2/$n $SCR &
  done; wait ;;
esac
