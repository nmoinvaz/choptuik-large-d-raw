#!/bin/bash
# #1153 h22 step (ii), restarted (t5's hc 05:05 UTC 14 Dec 2026, rule 2a): the 21-node pilot of D 3.0150 was stopped at a call boundary; its
# checkpoint (ckpt_D3.0150_M384.npz in D3.0150/, copied at the stop) is given the node at x 0.9875 (node_half.py --side horizon) and solved at the
# same D with the walk's junk flags (no --D, no --Delta0). This is the chain's stage 2; stage 3 starts from its state.
# Pass: N1-N3, converged (reason tol) in <= 6 calls with |F| < 1e-12, Delta within 1e-6 of the 21-node M 320 row (walk_check3.py).
# DRY=1 prints the plan. A rerun skips what exists.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
H=$S/h22
O=$S/cont384j
PY=$HOME/Source/venv-1153/bin/python3
P=$H/D3.0150
TABLE=$O/delta_tilted_lowD_b4118a19.csv
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; fi
mkdir -p $P
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
CK=$P/ckpt_D3.0150_M384.npz
[ -f $CK ] || { log "stage 2r: no checkpoint copy $CK"; exit 3; }
log "stage 2r start: D 3.0150 at M 384, 22 nodes, from ${CK##*/} (sha256 $(sha256sum $CK | cut -c1-16)), worktree rev $(git rev-parse --short=8 HEAD)"
OUT=$P/h22_start_D3.0150_M384.npz
if [ -n "${DRY:-}" ]; then echo "node_half $CK -> $OUT; pilot --tag cj30150h22 --junk 8 --tol 1e-12 --floor_cut 10 --start_max 1e-1 --it_max 6; walk_check3 bar 1e-6"; exit 0; fi
if [ ! -f $P/cj30150h22_D3.0150_M384.json ]; then
  if [ ! -f $OUT ]; then
    nice -n 10 $PY -u i1153/node_half.py $CK $OUT --side horizon --threads 10 > $P/node_half.out 2>&1
    rc=$?; log "stage 2r node_half rc $rc"
    [ $rc = 0 ] || { log "stage 2r FAIL: node_half failed; stop and report"; exit 6; }
  fi
  timeout 36000 nice -n 10 $PY -u i1153/pilot.py $OUT $P --tag cj30150h22 --threads 10 --start_max 1e-1 --tol 1e-12 --floor_cut 10 \
    --junk 8 --it_max 6 > $P/pilot.out 2>&1
  log "stage 2r pilot rc $?"
fi
RJ=($P/cj30150h22_D*_M384.json)
[ -f "${RJ[0]}" ] || { log "stage 2r FAIL: no pilot json"; exit 7; }
$PY -I $H/walk_check3.py ${RJ[0]} 3.0150 $TABLE 1e-6 $H/m320_22node_rows.csv > $P/check.out 2>&1; rc=$?
{ echo; echo "Result (walk_check3.py, exit $rc; node_half: $(jq -c '{ok,N1,N2,N3,block_between,block_between_fields,F_old,F_new}' ${OUT%.npz}.json)):"; sed 's/^/    /' $P/check.out; } >> $P/README.md
cat $P/check.out >> $H/run.out
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 D 3.0150 at M 384 with 22 nodes" >> $H/run.out 2>&1 || log "push failed"
[ $rc = 0 ] && log "stage 2r PASS" || { log "stage 2r FAIL"; exit 7; }
