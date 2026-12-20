#!/bin/bash
# #1302 stage 4: the M' check of the re-noded W102 (README.md here). Resample the seed to M' 256 and 384, solve both
# with stage 3's flags, compare each to the next M', score with seed_score.py, and check Delta_inf against stage 3's.
set -u
R=$HOME/Source/raw-1302m
O=$R/I1302-mm5/s4mcheck
IN=$HOME/Source/scratch-1302m/w102s4_D3.007719_M320
C=$HOME/Source/t5-1302s4m/hp
PY=$HOME/Source/venv-prab-M/bin/python
SHA=6da38561c74a1ae8a5b62bed2ca1a74477b590c68605226472a50de7e81fde47
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
export OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $O/mcheck4.log; }
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'); load $(sysctl -n vm.loadavg)"
[ "$(shasum -a 256 $IN.npz | cut -c1-64)" = $SHA ] || { log "STOP: the seed's sha256"; exit 1; }
for m in 256 384; do
  nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/R${m}_D3.007719_M${m}.npz --M $m > $O/resample_$m.out 2>&1; rc=$?
  log "resample M' $m rc $rc: $(tail -1 $O/resample_$m.out)"; [ $rc = 0 ] || { log "STOP: a resample gate failed"; exit 1; }
done
mkdir -p $O/smoke
nice -n 10 $PY i1153/pilot.py $O/R256_D3.007719_M256.npz $O/smoke --threads 4 --it_max 0 --tag smoke > $O/smoke/smoke.out 2>&1; rc=$?
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/smoke.out | head -1 | awk '{print $4}')
log "smoke rc $rc: state 0 |F| ${F:-none}"
python3 -c "import sys; f='${F:-nan}'; sys.exit(0 if f != 'nan' and float(f) < 1 else 1)" || { log "STOP: the smoke call failed"; exit 1; }
log "start m256s4 and m384s4"
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R256_D3.007719_M256.npz $O --threads 6 $FLAGS --tag m256s4 > $O/m256s4.out 2>&1 &
p1=$!
nice -n 10 timeout 14h $PY -u i1153/pilot.py $O/R384_D3.007719_M384.npz $O --threads 8 $FLAGS --tag m384s4 > $O/m384s4.out 2>&1 &
p2=$!
wait $p1; log "end m256s4 rc $?"
wait $p2; log "end m384s4 rc $?"
A=$O/m256s4_D3.007719_M256; B=$O/m384s4_D3.007719_M384
nice -n 10 $PY i1153/resample_tilted.py $A.npz $O/cmp320_D3.007719_M320.npz --M 320 --compare $IN.npz > $O/cmp320.out 2>&1
log "compare 320 rc $?: $(grep '^compare Delta' $O/cmp320.out)"
nice -n 10 $PY i1153/resample_tilted.py $IN.npz $O/cmp384_D3.007719_M384.npz --M 384 --compare $B.npz > $O/cmp384.out 2>&1
log "compare 384 rc $?: $(grep '^compare Delta' $O/cmp384.out)"
nice -n 10 $PY i1302/seed_score.py --a256 $A.json --a320 $IN.json --a384 $B.json --csv $O/mcheck4.csv > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
$PY $O/dinf_check.py $O/verdict.txt > $O/dinf.txt 2>&1; rc=$?
$PY $O/dinf_check.py $O/verdict.txt --mutate > $O/dinf_ctl.txt 2>&1; rcc=$?
log "C rc $rc, control rc $rcc: $(tail -1 $O/dinf.txt)"
