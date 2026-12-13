#!/bin/bash
# One M 320 Newton call from the call-2 state of D3.0109375f under one kernel (t5's hc 11:04 UTC 13 Dec, step 1's second
# branch): pilot.py STATE OUT --it_max 1 --no_resume --threads 10 from the kernel's own worktree and venv, alone.
# usage: bash run_320_ab.sh KERNEL   (v1153 | vmain | v1274)
set -u
AB=$HOME/Source/scratch1153/ab
K=$1
declare -A PY=( [v1153]=$HOME/Source/venv-1153/bin/python3 [vmain]=$HOME/Source/venv-main/bin/python3 [v1274]=$HOME/Source/venv-1274/bin/python3 )
declare -A WT=( [v1153]=$HOME/Source/choptuik-1153-nhf [vmain]=$HOME/Source/choptuik-main [v1274]=$HOME/Source/choptuik-1274 )
for u in i1153nh16t10 i1153nh16 i1153ab i1153jacab i1153jacab2; do
  [ "$(systemctl --user is-active $u)" = active ] && { echo "unit $u active: not starting"; exit 3; }
done
OUT=$AB/out320_$K
mkdir -p $OUT
cd ${WT[$K]}/hp || exit 3
echo "$(date -u '+%F %T') UTC M 320 call $K start, rev $(git rev-parse --short=9 HEAD), threads 10, hard stop 4500 s" >> $AB/m320.out
timeout 4500 nice -n 10 ${PY[$K]} -u i1153/pilot.py $AB/call2_ckpt.npz $OUT --it_max 1 --no_resume --threads 10 --tag ab320_$K \
  --tol 1e-20 --floor_cut 10 --min_cut 0 --allow_unraw > $OUT/run.out 2>&1
echo "$(date -u '+%F %T') UTC M 320 call $K end rc $?" >> $AB/m320.out
