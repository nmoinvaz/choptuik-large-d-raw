#!/bin/bash
# #1153 h22 step (i) (t5's hc 02:47 UTC 14 Dec 2026): the null test of the 22-node layout on venv-1153's kernel at M 320, D 3.0160.
# node_half.py (main 9781a75f4's file) adds the node at x 0.9875 beyond the last node; pilot.py solves the new state at the same D.
# Controls: node_half --mutate shift must exit 1 (N2 fails). Pass: N1-N3, converged, |Delta22 - Delta21| <= 1e-14 (h22_check.py null).
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
PY=$HOME/Source/venv-1153/bin/python3
IN=$S/nh_D3.0160_M320.npz
N=$H/null_D3.0160
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
mkdir -p $N
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
[ -f $IN ] || { log "stage 1: no input state $IN"; exit 3; }
log "stage 1 start: null test at M 320, D 3.0160, node_half sha $(sha256sum i1153/node_half.py | cut -c1-16), worktree rev $(git rev-parse --short=8 HEAD)"
nice -n 10 $PY -u i1153/node_half.py $IN $N/ctl_shift_D3.0160_M320.npz --side horizon --threads 10 --mutate shift > $N/ctl_shift.out 2>&1
rc=$?; log "stage 1 control node_half --mutate shift rc $rc (must be 1)"
[ $rc = 1 ] || { log "stage 1 FAIL: the control did not fail"; exit 5; }
OUT=$N/h22d_start_D3.0160_M320.npz
nice -n 10 $PY -u i1153/node_half.py $IN $OUT --side horizon --threads 10 > $N/node_half.out 2>&1
rc=$?; log "stage 1 node_half rc $rc"
[ $rc = 0 ] || { log "stage 1 FAIL: node_half failed (N1-N3 or a call into the kernel); stop and report"; exit 6; }
timeout 36000 nice -n 10 $PY -u i1153/pilot.py $OUT $N --tag nh3160h22d --tol 1e-26 --min_cut 0 --it_max 3 --threads 10 > $N/pilot.out 2>&1
log "stage 1 pilot rc $?"
RJ=($N/nh3160h22d_D*_M320.json)
[ -f "${RJ[0]}" ] || { log "stage 1 FAIL: no pilot json"; exit 7; }
$PY -I $H/h22_check.py null ${OUT%.npz}.json ${RJ[0]} > $N/check.out 2>&1; rc=$?
{ echo; echo "Result (h22_check.py null, exit $rc):"; sed 's/^/    /' $N/check.out; } >> $N/README.md
cat $N/check.out >> $H/run.out
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 null test at M 320, D 3.0160" >> $H/run.out 2>&1 || log "push failed"
[ $rc = 0 ] && log "stage 1 PASS" || { log "stage 1 FAIL"; exit 7; }
