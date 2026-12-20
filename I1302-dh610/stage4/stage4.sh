#!/bin/bash
# #1302 stage 4 (README.md here): re-node W102, solve it, then walk W103-W126.
set -u
R=$HOME/Source/raw-1302/I1302-dh610/stage4
S3=$HOME/Source/raw-1302/I1302-dh610/stage3
HP=$HOME/Source/t5-1302s4/hp
PY=$HOME/Source/venv-prab-L/bin/python
W=$S3/walk/w102s3_D3.007719_M320
SHA=3d73f560d66d2ba32813c6d9ad8789e623c64d53b41e7d8698a7b3e970372bfb
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
log() { echo "$(date -u '+%F %T') $*" >> $R/stage4.log; }
cd $HP || exit 1
log "code $(git -C $HP rev-parse --short=8 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
[ "$(sha256sum $W.npz | cut -d' ' -f1)" = $SHA ] || { log "STOP: W102's sha256"; exit 1; }
mkdir -p $R/rn $R/ctl $R/seed $R/walk
nice -n 10 $PY i1153/renode.py $W.npz $R/rn --taper 10 --threads 16 --tag rn4 > $R/rn/renode.out 2>&1; rc=$?
log "renode rc $rc: $(grep -c ': pass:' $R/rn/renode.out) of 4 checks pass"
[ $rc = 0 ] || { log "STOP: renode"; exit 1; }
for m in sign zero del_off; do
  nice -n 10 $PY i1153/renode.py $W.npz $R/ctl --taper 10 --threads 16 --tag rnc --mutate $m > $R/ctl/$m.out 2>&1; rc=$?
  log "control $m rc $rc: $(grep -o 'C[0-9]: FAIL' $R/ctl/$m.out | tr '\n' ' ')"
  [ $rc = 1 ] || { log "STOP: control $m did not fire"; exit 1; }
done
log "start the seed solve"
nice -n 10 timeout 14h $PY -u i1153/pilot.py $R/rn/rn4_D3.007719_M320.npz $R/seed --threads 16 $FLAGS --tag w102s4 > $R/seed/w102s4.out 2>&1; rc=$?
log "seed solve rc $rc"
$PY $R/score4.py $R/seed/w102s4_D3.007719_M320.json $W.json > $R/seed/verdict.txt 2>&1; rc=$?
$PY $R/score4.py $R/seed/w102s4_D3.007719_M320.json $S3/walk/w101s3_D3.007750_M320.json > $R/seed/verdict_ctl.txt 2>&1; rcc=$?
log "seed score rc $rc, control rc $rcc: $(tail -1 $R/seed/verdict.txt)"
[ $rc = 0 ] && [ $rcc = 1 ] || { log "STOP: the seed's bars"; exit 1; }
log "start the walk"
nice -n 10 $PY -u i1302/walk_s3.py --seed_k 247 --seed_state $R/seed/w102s4_D3.007719_M320 \
  --history $S3/walk/points.csv \
  --est $S3/seed/a256w66_D3.008844_M256.json,$S3/seed/a320w66_D3.008844_M320.json,$S3/seed/a384w66_D3.008844_M384.json \
  --est $S3/mcheck/m256w102_D3.007719_M256.json,$W.json,$S3/mcheck/m384w102_D3.007719_M384.json \
  --tag s4 --out $R/walk --k_end 223 --lanes 2 --threads 9 --cap_h 10 > $R/walk/walk.out 2>&1; rc=$?
log "walk rc $rc: $(tail -1 $R/walk/walk.log)"
