#!/bin/bash
# Jacobian A/B at M 80 (t5's hc 11:04 UTC 13 Dec): step_timing_check.py of each kernel's worktree, installed driver,
# 10 threads, 3 reps (block and dense f64 Newton calls at hp/data/lowD_states/highm15_D3.7000_M80.npz). Run alone.
set -u
AB=$HOME/Source/scratch1153/ab
declare -A PY=( [v1153]=$HOME/Source/venv-1153/bin/python3 [vmain]=$HOME/Source/venv-main/bin/python3 [v1274]=$HOME/Source/venv-1274/bin/python3 )
declare -A WT=( [v1153]=$HOME/Source/choptuik-1153-nhf [vmain]=$HOME/Source/choptuik-main [v1274]=$HOME/Source/choptuik-1274 )
log() { echo "$(date -u '+%F %T') UTC $*" >> $AB/jac/jac.out; }
for u in i1153nh16t10 i1153nh16 i1153ab; do
  [ "$(systemctl --user is-active $u)" = active ] && { echo "unit $u active: not starting"; exit 3; }
done
for P in ${PASSES:-1}; do
  for K in v1153 vmain v1274; do
    cd ${WT[$K]}/hp || exit 3
    log "pass $P $K start rev $(git rev-parse --short=9 HEAD)"
    timeout 1500 nice -n 10 ${PY[$K]} -u step_timing_check.py --driver=installed --threads 10 --reps 3 > $AB/jac/${K}_p$P.out 2>&1
    log "pass $P $K rc $?"
  done
done
log "all done"
