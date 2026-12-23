#!/bin/bash
# #1326: t5's checks of Z2's held state before any release: the ks gate on it, then a second held solve from the seed with
# Delta lowered by 1.0e-3 (seeds/g1291_z2low.npz), with its own ks gate. PID: the first held solve's process. env HP, PY
{
PID=$1; T=$2
HERE=$(cd "$(dirname "$0")" && pwd)
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD)
gate() { $PY -u ks_gate.py $1/jump/jump_s_D1291.0000.npz --bar 1e-64 --threads $T --step 100 > $1/jump/ks_gate.log 2>&1; echo "ks gate $(grep -oE '^gate ks [0-9]+' $1/jump/ks_gate.log | awk '{print $3}') rc $? $(date -u '+%m-%d %H:%M:%S')" >> $1/run.log; }
wait-arriba pid $PID --timeout 2h
grep -q "^  converged" $HERE/z2_D1291/jump/jump.log && gate $HERE/z2_D1291
O=$HERE/z2low_D1291; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O/jump
echo "start z2low D 1291 ks 1954 kc 220 a 8.0 threads $T commit $C held solve and ks gate only $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log
$PY -u form_s.py jump $O/jump --D 1291 --states_s $HERE/seeds/g1291_z2low.npz --deg 0 --held 1 --mob 8.0 --ks 1954 --kc 220 --delta fit \
  --tol 1e-300 --it_max 12 --own 1 --threads $T --commit $C > $O/jump/jump.log 2>&1
echo "held solve rc $? $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log
grep -q "^  converged" $O/jump/jump.log && gate $O
echo "end $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log
exit
}
