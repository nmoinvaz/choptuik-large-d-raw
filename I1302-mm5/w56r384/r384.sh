#!/bin/bash
# #1302: a third M' at W56 (registered on #1302, comment 7859070810). a320w56 resampled to M' 384 by main's
# resample_tilted.py (must equal the Mac's rs384w56 byte for byte), a smoke call, then pilot.py with stage 3's flags.
# Every step logs to r384.log; a failed gate or check stops the run.
set -u
R=$HOME/Source/raw-1302m
O=$R/I1302-mm5/w56r384
IN=$HOME/Source/scratch-1302m
C=$HOME/Source/t5-1302m/hp
PY=$HOME/Source/venv-prab-M/bin/python
CAP_H=${CAP_H:-14}; THR=${THR:-6}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/r384.log; }
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)')"
echo "$(shasum -a 256 $IN/a320w56_D3.009156_M320.npz)" >> $O/r384.log
nice -n 10 $PY i1153/resample_tilted.py $IN/a320w56_D3.009156_M320.npz $O/rs384w56_D3.009156_M384.npz --M 384 > $O/rs384.out 2>&1; rc=$?
log "resample rc $rc: $(tail -1 $O/rs384.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
h=$(shasum -a 256 $O/rs384w56_D3.009156_M384.npz | cut -c1-64)
log "rs384w56 sha256 $h"
[ "$h" = 1af1ffce6168de25be45ed39cafe42d9a099af3d8b82077abf6f13f672d765c4 ] || { log "STOP: not the Mac's file"; exit 1; }
mkdir -p $O/smoke
nice -n 10 $PY i1153/pilot.py $O/rs384w56_D3.009156_M384.npz $O/smoke --threads 4 --it_max 0 --tag smoke_r384 > $O/smoke/r384.out 2>&1; rc=$?
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/r384.out | head -1 | awk '{print $4}')
log "smoke rc $rc: state 0 |F| ${F:-none}"
grep -q 'it_max, converged False' $O/smoke/r384.out && [ -n "$F" ] || { log "STOP: the smoke call failed"; exit 1; }
log "start r384w56"
nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $O/rs384w56_D3.009156_M384.npz $O --threads $THR $FLAGS --tag r384w56 > $O/r384w56.out 2>&1
log "end r384w56 rc $?: $(grep -o 'state [0-9]*: |F| [0-9.e+-]*' $O/r384w56.out | tail -1)"
nice -n 10 $PY i1153/resample_tilted.py $IN/a320w56_D3.009156_M320.npz $O/cmp384_D3.009156_M384.npz --M 384 \
  --compare $O/r384w56_D3.009156_M384.npz > $O/cmp384.out 2>&1
log "compare rc $?: $(grep -c '^compare' $O/cmp384.out) blocks"
