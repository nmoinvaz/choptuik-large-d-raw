#!/bin/bash
# #1302 stage 5: the M' check of W150, the walk's last point (README.md here).
set -u
R=$HOME/Source/raw-1302
O=$R/I1302-dh610/stage5/mcheck150
IN=$R/I1302-dh610/stage5/walk/w150s5_D3.006219_M320
C=$HOME/Source/t5-1302s4/hp
PY=$HOME/Source/venv-prab-L/bin/python
SHA=f676fa71d5eb7880cd2ad5358224be899921dc0d54de0f0df9195cb62d46ddfa
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $O/mcheck150.log; }
smoke() { # M
  nice -n 10 $PY i1153/pilot.py $O/R$1_D3.006219_M$1.npz $O/smoke --threads 8 --it_max 0 --tag smoke$1 > $O/smoke/smoke$1.out 2>&1
  F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/smoke$1.out | head -1 | awk '{print $4}')
  log "smoke M' $1: state 0 |F| ${F:-none}"
  $PY -c "import sys; f='${F:-nan}'; sys.exit(0 if f != 'nan' and float(f) < 1 else 1)" || { log "STOP: the smoke call failed"; exit 1; }
}
resample() { # M
  nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/R$1_D3.006219_M$1.npz --M $1 > $O/resample_$1.out 2>&1; rc=$?
  log "resample M' $1 rc $rc: $(tail -1 $O/resample_$1.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
}
cd $C || exit 1
mkdir -p $O/smoke
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
[ "$(sha256sum $IN.npz | cut -c1-64)" = $SHA ] || { log "STOP: W150's sha256"; exit 1; }
nice -n 10 $PY i1302/seed_score.py --selftest > $O/selftest.txt 2>&1; s0=$?
nice -n 10 $PY i1302/seed_score.py --selftest --mutate tail > $O/selftest_tail.txt 2>&1; s1=$?
nice -n 10 $PY i1302/seed_score.py --selftest --mutate bar > $O/selftest_bar.txt 2>&1; s2=$?
log "seed_score selftest rc $s0, controls tail rc $s1, bar rc $s2"
[ $s0 = 0 ] && [ $s1 = 1 ] && [ $s2 = 1 ] || { log "STOP: seed_score's selftest or a control"; exit 1; }
for m in 256 384; do resample $m; done
smoke 256
log "start m256s5 and m384s5"
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R256_D3.006219_M256.npz $O --threads 8 $FLAGS --tag m256s5 > $O/m256s5.out 2>&1 &
p1=$!
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R384_D3.006219_M384.npz $O --threads 12 $FLAGS --tag m384s5 > $O/m384s5.out 2>&1 &
p2=$!
wait $p1; log "end m256s5 rc $?"
wait $p2; log "end m384s5 rc $?"
A=$O/m256s5_D3.006219_M256; B=$O/m384s5_D3.006219_M384
nice -n 10 $PY i1153/resample_tilted.py $A.npz $O/cmp320_D3.006219_M320.npz --M 320 --compare $IN.npz > $O/cmp320.out 2>&1
log "compare 320 rc $?: $(grep '^compare Delta' $O/cmp320.out)"
nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/cmp384_D3.006219_M384.npz --M 384 --compare $B.npz > $O/cmp384.out 2>&1
log "compare 384 rc $?: $(grep '^compare Delta' $O/cmp384.out)"
nice -n 10 $PY i1302/seed_score.py --a256 $A.json --a320 $IN.json --a384 $B.json --csv $O/mcheck150.csv > $O/verdict.txt 2>&1; rc=$?
log "score rc $rc: $(tail -1 $O/verdict.txt)"
[ $rc = 0 ] && { log "done: S2 PASS, no M' 512"; exit 0; }
grep -q 'S1.*converged True.*converged True.*converged True' $O/verdict.txt || { log "STOP: S1 failed, no M' 512"; exit 1; }
resample 512
smoke 512
log "start m512s5"
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R512_D3.006219_M512.npz $O --threads 18 $FLAGS --tag m512s5 > $O/m512s5.out 2>&1; log "end m512s5 rc $?"
E5=$O/m512s5_D3.006219_M512.json
$PY $O/score512.py $A.json $IN.json $B.json $E5 --mutate > $O/verdict512_mutate.txt 2>&1; log "bar T control rc $?: $(tail -1 $O/verdict512_mutate.txt)"
$PY $O/score512.py $A.json $IN.json $B.json $E5 > $O/verdict512.txt 2>&1; log "bar T rc $?: $(tail -1 $O/verdict512.txt)"
log "done"
