#!/bin/bash
# #1302 stage 6, from W154 on: one point at a time from its nearest solved neighbours (README.md here).
set -u
R=$HOME/Source/raw-1302/I1302-dh610/stage6
S5=$HOME/Source/raw-1302/I1302-dh610/stage5
S4=$HOME/Source/raw-1302/I1302-dh610/stage4
HP=$HOME/Source/t5-1302s6/hp
PY=$HOME/Source/venv-prab-L/bin/python
log() { echo "$(date -u '+%F %T') $*" >> $R/stage6.log; }
stop() { log "STOP: $*"; exit 1; }
cd $HP || exit 1
log "stage6b: code $(git -C $HP rev-parse --short=8 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
nice -n 10 $PY i1302/walk_s3.py --selftest > $R/selftest_b.out 2>&1 || stop "selftest_b"
nice -n 10 $PY i1302/walk_s3.py --selftest --mutate lead > $R/selftest_b_lead.out 2>&1; rc=$?
[ $rc = 1 ] || stop "control lead did not fire"
log "start the walk from W154"
nice -n 10 $PY -u i1302/walk_s3.py --seed_k 199 --seed_state $S5/mcheck150/m384s5_D3.006219_M384 --history $S5/walk/points.csv \
  --third $S4/mcheck126/m384s4_D3.006969_M384 --stride 2 --M 384 --p3 5e-7 --tag s6 --out $R/walk --k_end 151 --lanes 1 --lead 1 \
  --start_max 5e-3 --threads 20 --cap_h 7 >> $R/walk/walk.out 2>&1; rc=$?
log "walk rc $rc: $(tail -1 $R/walk/walk.log)"
