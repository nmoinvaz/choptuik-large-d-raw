#!/bin/bash
# #1302 stage 6 (README.md here): walk on from W150 at M' 384 on every second point, W152-W198.
set -u
R=$HOME/Source/raw-1302/I1302-dh610/stage6
S5=$HOME/Source/raw-1302/I1302-dh610/stage5
S4=$HOME/Source/raw-1302/I1302-dh610/stage4
HP=$HOME/Source/t5-1302s6/hp
PY=$HOME/Source/venv-prab-L/bin/python
SEED=$S5/mcheck150/m384s5_D3.006219_M384
log() { echo "$(date -u '+%F %T') $*" >> $R/stage6.log; }
stop() { log "STOP: $*"; exit 1; }
cd $HP || exit 1
log "code $(git -C $HP rev-parse --short=8 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
(cd $S5 && sha256sum -c --quiet $R/SHA256SUMS) || stop "SHA256SUMS"
nice -n 10 $PY i1302/walk_s3.py --selftest > $R/selftest.out 2>&1; rc=$?
log "selftest rc $rc"
[ $rc = 0 ] || stop selftest
for m in delta0 order p3 est; do
  nice -n 10 $PY i1302/walk_s3.py --selftest --mutate $m > $R/selftest_$m.out 2>&1; rc=$?
  log "control $m rc $rc"
  [ $rc = 1 ] || stop "control $m did not fire"
done
for w in 148:w148s5r_D3.006281 146:w146s5r_D3.006344; do
  n=${w%%:*}
  nice -n 10 $PY i1153/resample_tilted.py $S5/walk/${w#*:}_M320.npz $R/R_w$n.npz --M 384 > $R/resample_w$n.out 2>&1; rc=$?
  log "resample W$n rc $rc: $(grep -h 'RESAMPLE' $R/resample_w$n.out | tail -1)"
  [ $rc = 0 ] || stop "resample W$n"
done
T="$S4/mcheck126/m384s4_D3.006969_M384.npz $S4/mcheck126/R384_D3.006969_M384.npz $S5/mcheck150/R384_D3.006219_M384.npz"
nice -n 10 $PY i1302/shift_history.py $T $R/shifttest.npz --check $SEED.npz > $R/shifttest.out 2>&1; rc=$?
log "shift test rc $rc: $(tail -1 $R/shifttest.out)"
[ $rc = 0 ] || stop "shift test"
nice -n 10 $PY i1302/shift_history.py $T $R/shifttest_sign.npz --check $SEED.npz --mutate=sign > $R/shifttest_sign.out 2>&1; rc=$?
log "shift control sign rc $rc: $(tail -1 $R/shifttest_sign.out)"
[ $rc = 1 ] || stop "the shift control did not fire"
for n in 148 146; do
  nice -n 10 $PY i1302/shift_history.py $SEED.npz $S5/mcheck150/R384_D3.006219_M384.npz $R/R_w$n.npz $R/H_w$n.npz > $R/shift_w$n.out 2>&1 || stop "shift W$n"
  log "shift W$n: $(tail -1 $R/shift_w$n.out)"
done
mkdir -p $R/walk
log "start the walk"
nice -n 10 $PY -u i1302/walk_s3.py --seed_k 199 --seed_state $SEED --history $S5/walk/points.csv --history_states $R/H_w148,$R/H_w146 \
  --stride 2 --M 384 --p3 5e-7 --tag s6 --out $R/walk --k_end 151 --lanes 2 --threads 10 --cap_h 10 > $R/walk/walk.out 2>&1; rc=$?
log "walk rc $rc: $(tail -1 $R/walk/walk.log)"
