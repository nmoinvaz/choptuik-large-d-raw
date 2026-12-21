#!/bin/bash
# #1302 stage 4: the M' check of the walk's last point W126 (README.md here). Resample W126 to M' 256 and 384, solve both
# with stage 3's flags, compare each to the next M', and score with seed_score.py (with its selftest and controls).
set -u
R=$HOME/Source/raw-1302
O=$R/I1302-dh610/stage4/mcheck126
IN=$R/I1302-dh610/stage4/walk/w126s4_D3.006969_M320
C=$HOME/Source/t5-1302s4/hp
PY=$HOME/Source/venv-prab-L/bin/python
SHA=b89d2c18f7a80f1f869ae2a7aefe6c6695babd7ab6a75d2a7effd69b6bbff682
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $O/mcheck126.log; }
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(cut -d' ' -f1-3 /proc/loadavg)"
[ "$(sha256sum $IN.npz | cut -c1-64)" = $SHA ] || { log "STOP: W126's sha256"; exit 1; }
nice -n 10 $PY i1302/seed_score.py --selftest > $O/selftest.txt 2>&1; s0=$?
nice -n 10 $PY i1302/seed_score.py --selftest --mutate tail > $O/selftest_tail.txt 2>&1; s1=$?
nice -n 10 $PY i1302/seed_score.py --selftest --mutate bar > $O/selftest_bar.txt 2>&1; s2=$?
log "seed_score selftest rc $s0, controls tail rc $s1, bar rc $s2"
[ $s0 = 0 ] && [ $s1 = 1 ] && [ $s2 = 1 ] || { log "STOP: seed_score's selftest or a control"; exit 1; }
for m in 256 384; do
  nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/R${m}_D3.006969_M${m}.npz --M $m > $O/resample_$m.out 2>&1; rc=$?
  log "resample M' $m rc $rc: $(tail -1 $O/resample_$m.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
done
mkdir -p $O/smoke
nice -n 10 $PY i1153/pilot.py $O/R256_D3.006969_M256.npz $O/smoke --threads 4 --it_max 0 --tag smoke > $O/smoke/smoke.out 2>&1; rc=$?
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/smoke.out | head -1 | awk '{print $4}')
log "smoke rc $rc: state 0 |F| ${F:-none}"
python3 -c "import sys; f='${F:-nan}'; sys.exit(0 if f != 'nan' and float(f) < 1 else 1)" || { log "STOP: the smoke call failed"; exit 1; }
log "start m256s4 and m384s4"
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R256_D3.006969_M256.npz $O --threads 8 $FLAGS --tag m256s4 > $O/m256s4.out 2>&1 &
p1=$!
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R384_D3.006969_M384.npz $O --threads 12 $FLAGS --tag m384s4 > $O/m384s4.out 2>&1 &
p2=$!
wait $p1; log "end m256s4 rc $?"
wait $p2; log "end m384s4 rc $?"
A=$O/m256s4_D3.006969_M256; B=$O/m384s4_D3.006969_M384
nice -n 10 $PY i1153/resample_tilted.py $A.npz $O/cmp320_D3.006969_M320.npz --M 320 --compare $IN.npz > $O/cmp320.out 2>&1
log "compare 320 rc $?: $(grep '^compare Delta' $O/cmp320.out)"
nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/cmp384_D3.006969_M384.npz --M 384 --compare $B.npz > $O/cmp384.out 2>&1
log "compare 384 rc $?: $(grep '^compare Delta' $O/cmp384.out)"
nice -n 10 $PY i1302/seed_score.py --a256 $A.json --a320 $IN.json --a384 $B.json --csv $O/mcheck126.csv > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
log "done"
