#!/bin/bash
# Residual-only A/B of three kernels on the call-2 state of D3.0109375f (t5's hc 10:13 UTC 13 Dec).
# Each run: pilot.py STATE OUT --it_max 0 --no_resume --threads T, from its own worktree with its own venv; the
# "state 0: |F| ... (N s)" line holds the residual (and profile) seconds. Order ABC ABC ABC at T 10, then ABC at T 16,
# then the control (start npz, whose |F| is known). Run alone: call 3's unit must have ended.
set -u
AB=$HOME/Source/scratch1153/ab
STATE=$AB/call2_ckpt.npz
START=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.0109375f/nh3109375fs_D3.010937_M320.npz
declare -A PY=( [v1153]=$HOME/Source/venv-1153/bin/python3 [vmain]=$HOME/Source/venv-main/bin/python3 [v1274]=$HOME/Source/venv-1274/bin/python3 )
declare -A WT=( [v1153]=$HOME/Source/choptuik-1153-nhf [vmain]=$HOME/Source/choptuik-main [v1274]=$HOME/Source/choptuik-1274 )
log() { echo "$(date -u '+%F %T') UTC $*" >> $AB/ab.out; }
if [ "$(systemctl --user is-active i1153nh16t10)" = active ] || [ "$(systemctl --user is-active i1153nh16)" = active ]; then
  echo "a pilot unit is still active: not starting"; exit 3
fi
one() {   # kernel T rep state tag
  local K=$1 T=$2 R=$3 S=$4 TAG=$5
  local OUT=$AB/out/${TAG}_${K}_${T}_${R}
  mkdir -p $OUT
  cd ${WT[$K]}/hp || return 3
  log "run $TAG $K T $T rep $R rev $(git rev-parse --short=9 HEAD)"
  timeout 900 nice -n 10 ${PY[$K]} -u i1153/pilot.py $S $OUT --it_max 0 --no_resume --threads $T --tag ab_${K}_${T}_${R} --allow_unraw > $OUT/run.out 2>&1
  log "run $TAG $K T $T rep $R rc $? $(grep -h 'state 0:' $OUT/run.out | sed 's/ Delta.*(/ (/' | cut -c1-80)"
}
for R in 1 2 3; do for K in v1153 vmain v1274; do one $K 10 $R $STATE ab; done; done
for K in v1153 vmain v1274; do one $K 16 1 $STATE ab; done
one vmain 10 1 $START ctl
log "all runs done"
