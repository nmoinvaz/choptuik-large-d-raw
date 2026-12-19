#!/bin/bash
# #1302: W66 at M' 384 (registered on #1302, comment 7859798258). The seed's a320w66 resampled to M' 384 by main's
# resample_tilted.py, a smoke call, then pilot.py with stage 3's flags, then --compare.
# Every step logs to r384.log; a failed gate or check stops the run.
set -u
R=$HOME/Source/raw-1302m
O=$R/I1302-mm5/w66r384
IN=$HOME/Source/scratch-1302m
C=$HOME/Source/t5-1302m/hp
PY=$HOME/Source/venv-prab-M/bin/python
CAP_H=${CAP_H:-14}; THR=${THR:-6}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/r384.log; }
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)')"
echo "$(shasum -a 256 $IN/a320w66_D3.008844_M320.npz)" >> $O/r384.log
nice -n 10 $PY i1153/resample_tilted.py $IN/a320w66_D3.008844_M320.npz $O/rs384w66_D3.008844_M384.npz --M 384 > $O/rs384.out 2>&1; rc=$?
log "resample rc $rc: $(tail -1 $O/rs384.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
h=$(shasum -a 256 $O/rs384w66_D3.008844_M384.npz | cut -c1-64)
log "rs384w66 sha256 $h"
mkdir -p $O/smoke
nice -n 10 $PY i1153/pilot.py $O/rs384w66_D3.008844_M384.npz $O/smoke --threads 4 --it_max 0 --tag smoke_r384 > $O/smoke/r384.out 2>&1; rc=$?
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/r384.out | head -1 | awk '{print $4}')
log "smoke rc $rc: state 0 |F| ${F:-none}"
grep -q 'it_max, converged False' $O/smoke/r384.out && [ -n "$F" ] || { log "STOP: the smoke call failed"; exit 1; }
log "start r384w66"
nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $O/rs384w66_D3.008844_M384.npz $O --threads $THR $FLAGS --tag r384w66 > $O/r384w66.out 2>&1
log "end r384w66 rc $?: $(grep -o 'state [0-9]*: |F| [0-9.e+-]*' $O/r384w66.out | tail -1)"
nice -n 10 $PY i1153/resample_tilted.py $IN/a320w66_D3.008844_M320.npz $O/cmp384_D3.008844_M384.npz --M 384 \
  --compare $O/r384w66_D3.008844_M384.npz > $O/cmp384.out 2>&1
log "compare rc $?: $(grep -c '^compare' $O/cmp384.out) blocks"
