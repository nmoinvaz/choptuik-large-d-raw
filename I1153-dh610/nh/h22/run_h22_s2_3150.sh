#!/bin/bash
# #1153 h22 step (ii) (t5's hc 02:47 UTC 14 Dec 2026): the converged M 384 state at D 3.0150 (the walk's cj30150) given the node at x 0.9875,
# then solved at the same D with the walk's junk pilot (--junk 8, no --D, no --Delta0). Pass: N1-N3, converged in <= 4 calls, |F| <= 1e-12.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
P=$H/D3.0150
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
mkdir -p $P
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
IN=($O/D3.0150/cj30150_D3.0150_M384.npz)
[ -f "${IN[0]}" ] || { log "stage 2: no converged 21-node state at 3.0150"; exit 3; }
log "stage 2 start: D 3.0150 at M 384, from ${IN[0]##*/}"
OUT=$P/h22_start_D3.0150_M384.npz
if [ ! -f $P/cj30150h22_D3.0150_M384.json ]; then
  nice -n 10 $PY -u i1153/node_half.py ${IN[0]} $OUT --side horizon --threads 10 > $P/node_half.out 2>&1
  rc=$?; log "stage 2 node_half rc $rc"
  [ $rc = 0 ] || { log "stage 2 FAIL: node_half failed; stop and report"; exit 6; }
  timeout 36000 nice -n 10 $PY -u i1153/pilot.py $OUT $P --tag cj30150h22 --threads 10 --junk 8 --tol 1e-15 --floor_cut 10 --it_max 4 > $P/pilot.out 2>&1
  log "stage 2 pilot rc $?"
fi
RJ=($P/cj30150h22_D*_M384.json)
[ -f "${RJ[0]}" ] || { log "stage 2 FAIL: no pilot json"; exit 7; }
$PY -I $H/h22_check.py conv ${OUT%.npz}.json ${RJ[0]} $O/D3.0150/cj30150_D3.0150_M384.json > $P/check.out 2>&1; rc=$?
{ echo; echo "Result (h22_check.py conv, exit $rc):"; sed 's/^/    /' $P/check.out; } >> $P/README.md
cat $P/check.out >> $H/run.out
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 D 3.0150 at M 384 with 22 nodes" >> $H/run.out 2>&1 || log "push failed"
[ $rc = 0 ] && log "stage 2 PASS" || { log "stage 2 FAIL"; exit 7; }
