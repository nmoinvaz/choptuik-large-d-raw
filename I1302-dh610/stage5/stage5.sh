#!/bin/bash
# #1302 stage 5 (README.md here): walk on from W126, W127-W150, on stage 4's nodes and chart.
set -u
R=$HOME/Source/raw-1302/I1302-dh610/stage5
S4=$HOME/Source/raw-1302/I1302-dh610/stage4
HP=$HOME/Source/t5-1302s4/hp
PY=$HOME/Source/venv-prab-L/bin/python
W=$S4/walk/w126s4r_D3.006969_M320
SHA=6116baf4a1c412d221e9c11599588d2b81ccb84a718bbd817b21a4b475437287
log() { echo "$(date -u '+%F %T') $*" >> $R/stage5.log; }
cd $HP || exit 1
log "code $(git -C $HP rev-parse --short=8 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
[ "$(sha256sum $W.npz | cut -d' ' -f1)" = $SHA ] || { log "STOP: W126's sha256"; exit 1; }
(cd $R/est && sha256sum -c --quiet SHA256SUMS) || { log "STOP: est/SHA256SUMS"; exit 1; }
nice -n 10 $PY i1302/walk_s3.py --selftest > $R/selftest.out 2>&1; rc=$?
log "selftest rc $rc"
[ $rc = 0 ] || { log "STOP: selftest"; exit 1; }
for m in delta0 order p3 est; do
  nice -n 10 $PY i1302/walk_s3.py --selftest --mutate $m > $R/selftest_$m.out 2>&1; rc=$?
  log "control $m rc $rc"
  [ $rc = 1 ] || { log "STOP: control $m did not fire"; exit 1; }
done
mkdir -p $R/walk
log "start the walk"
nice -n 10 $PY -u i1302/walk_s3.py --seed_k 223 --seed_state $W --history $S4/walk/points.csv \
  --est $R/est/m256s4_D3.007719_M256.json,$S4/seed/w102s4_D3.007719_M320.json,$R/est/m384s4_D3.007719_M384.json \
  --est $S4/mcheck126/m256s4_D3.006969_M256.json,$S4/walk/w126s4_D3.006969_M320.json,$S4/mcheck126/m384s4_D3.006969_M384.json \
  --tag s5 --out $R/walk --k_end 199 --lanes 2 --threads 9 --cap_h 10 > $R/walk/walk.out 2>&1; rc=$?
log "walk rc $rc: $(tail -1 $R/walk/walk.log)"
