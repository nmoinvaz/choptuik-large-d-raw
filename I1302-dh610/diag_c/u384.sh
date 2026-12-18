#!/bin/bash
# #1302: the M 384 test of stage 2's chart offset (registered on #1302, comment 7840267564). U320's converged state put
# on M 384 by resample_tilted.py (same smooth chart, gates R1-R4) and solved by pilot.py with stage 2's flags; then
# chart_offset_score.py against B384. Every step logs to u384.log; a failed gate or check stops the run.
set -u
R=/home/nathan/Source/raw-1302
O=$R/I1302-dh610/diag_c
S2=$R/I1302-dh610/stage2
C=/home/nathan/Source/t5-1302d/hp     # c5231111 + resample_tilted.py (25414a4a) + chart_offset_score.py (fda0d55d)
PY=/home/nathan/Source/venv-prab-M/bin/python
CAP_H=${CAP_H:-16}; THR=${THR:-10}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/u384.log; }
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), resample_tilted.py blob $(git -C $C hash-object --no-filters i1153/resample_tilted.py | cut -c1-9), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'), load $(cut -d' ' -f1-3 /proc/loadavg)"
echo "1f4ecd58485b3018ac5954432f5110239a25548c6a133342d18aba2e92c20934  $S2/u320w56_D3.009156_M320.npz" | sha256sum -c - >> $O/u384.log 2>&1 || { log "STOP: input sha256 mismatch"; exit 1; }
nice -n 10 $PY i1153/resample_tilted.py --selftest > $O/rs_selftest.out 2>&1; rc=$?
log "resample selftest rc $rc: $(tail -1 $O/rs_selftest.out)"; [ $rc = 0 ] || { log "STOP: the resample selftest failed"; exit 1; }
nice -n 10 $PY i1153/resample_tilted.py $S2/u320w56_D3.009156_M320.npz $O/U384s_D3.009156_M384.npz --M 384 > $O/rs_u384.out 2>&1; rc=$?
log "resample rc $rc: $(tail -1 $O/rs_u384.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
mkdir -p $O/smoke
# pilot.py exits 1 at --it_max 0 (not converged): the smoke passes on its state 0 line and its it_max stop
nice -n 10 $PY i1153/pilot.py $O/U384s_D3.009156_M384.npz $O/smoke --threads 4 --it_max 0 --tag smoke_u384 > $O/smoke/u384.out 2>&1; rc=$?
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/u384.out | head -1 | awk '{print $4}')
log "smoke rc $rc: state 0 |F| ${F:-none} (B384's start 7.95e-03)"
grep -q 'it_max, converged False' $O/smoke/u384.out && [ -n "$F" ] || { log "STOP: the smoke call failed"; exit 1; }
log "start u384w56"
nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $O/U384s_D3.009156_M384.npz $O --threads $THR $FLAGS --tag u384w56 > $O/u384w56.out 2>&1
log "end u384w56 rc $?"
$PY i1302/chart_offset_score.py --u320 $S2/u320w56_D3.009156_M320.json --u384 $O/u384w56_D3.009156_M384.json \
  --a320 $S2/a320w56_D3.009156_M320.json > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
