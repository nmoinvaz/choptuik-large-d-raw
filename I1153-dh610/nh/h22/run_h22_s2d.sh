#!/bin/bash
# #1153 h22 stage 2 (d version: the input is the 21-node state at its floor, cj30150v16_D3.0150_M384_fail.npz, |F| 3.18e-11 at the horizon end, accepted by t5 as the 21-node row; c version; t5's hc 06:15 UTC 14 Dec 2026): the converged 21-node M 384 state of D 3.0150 (the walk's cj30150v16, junk 16) given the
# node at x 0.9875 (node_half.py --side horizon), then solved at the same D with main's pilot e1e775d8b: --junk $JUNK (start 24) --junk_edge $EDGE (8),
# --tol 1e-15 --floor_cut 10 --it_max 4 as the original stage 2. Pass: N1-N3, converged in <= 4 calls, |F| <= 1e-12 (h22_check.py conv). Its Delta22 -
# Delta21 is the 21-node row's error at M 384. The first call's junk_edge_sigma must agree with the window's sigmas to 1e-2 (window_log.py --next:
# EDGE_MISMATCH ends the stage; drop --junk_edge and report). Writes the next point's window to window_next.txt.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
P=$H/D3.0150
JUNK=${JUNK:-24}
EDGE=${EDGE:-8}
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
mkdir -p $P
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
IN=($O/D3.0150/cj30150v16_D3.0150_M384_fail.npz)
IJ=$O/D3.0150/cj30150v16_D3.0150_M384.json
[ -f "${IN[0]}" ] && [ -f $IJ ] || { log "stage 2: no 21-node state at its floor at 3.0150"; exit 3; }
log "stage 2 start: D 3.0150 at M 384 from ${IN[0]##*/}, junk $JUNK, junk_edge $EDGE, pilot_e1e775d8b.py sha256 $(sha256sum i1153/pilot_e1e775d8b.py | cut -c1-8)"
OUT=$P/h22_start_D3.0150_M384.npz
if [ ! -f $P/cj30150h22_D3.0150_M384.json ]; then
  nice -n 10 $PY -u i1153/node_half.py ${IN[0]} $OUT --side horizon --threads 10 > $P/node_half.out 2>&1
  rc=$?; log "stage 2 node_half rc $rc"
  [ $rc = 0 ] || { log "stage 2 FAIL: node_half failed; stop and report"; exit 6; }
  timeout 36000 nice -n 10 $PY -u i1153/pilot_e1e775d8b.py $OUT $P --tag cj30150h22 --threads 10 --junk $JUNK --junk_edge $EDGE --tol 1e-15 \
    --floor_cut 10 --it_max 4 > $P/pilot.out 2>&1
  log "stage 2 pilot rc $?"
fi
RJ=($P/cj30150h22_D*_M384.json)
[ -f "${RJ[0]}" ] || { log "stage 2 FAIL: no pilot json"; exit 7; }
$PY -I $H/h22_check.py conv ${OUT%.npz}.json ${RJ[0]} $IJ > $P/check.out 2>&1; rc=$?
{ echo; echo "Result (h22_check.py conv, exit $rc):"; sed 's/^/    /' $P/check.out; } >> $P/README.md
cat $P/check.out >> $H/run.out
NW=$($PY -I $H/window_log.py --next $P/cj30150h22_D*_M384.jsonl 2>> $H/run.out); wrc=$?
log "stage 2 window $JUNK, next window $NW (window_log.py --next rc $wrc)"
$PY -I $H/window_log.py --out $H/junk_window_h22.csv $P/cj30150h22_D*_M384.jsonl >> $H/run.out 2>&1
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 D 3.0150 at M 384 with 22 nodes" >> $H/run.out 2>&1 || log "push failed"
[ $rc = 0 ] && log "stage 2 PASS" || { log "stage 2 FAIL"; exit 7; }
[ $wrc = 0 ] || { log "stage 2: window rule ended the chain ($NW): report"; exit 9; }
echo $NW > $H/window_next.txt
