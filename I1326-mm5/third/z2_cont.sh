#!/bin/bash
# #1326: after z2_checks.sh: the ks gate on Z2's first held state (converged or not, t5 asked for it), then each held solve
# that used all its steps goes on from its saved state with --it_max 30. PID: z2_checks.sh's process. env HP, PY
# usage: z2_cont.sh PID THREADS
{
PID=$1; T=$2
HERE=$(cd "$(dirname "$0")" && pwd)
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD)
say() { echo "$2 $(date -u '+%m-%d %H:%M:%S')" >> $1/run.log; }
gate() { $PY -u ks_gate.py $1/$2/jump_s_D1291.0000.npz --bar 1e-64 --threads $T --step 100 > $1/$2/ks_gate.log 2>&1; say $1 "$2 ks gate $(grep -oE '^gate ks [0-9]+' $1/$2/ks_gate.log | awk '{print $3}') (rc $?)"; }
wait-arriba pid $PID --timeout 2h
[ -e $HERE/z2_D1291/jump/ks_gate.log ] || gate $HERE/z2_D1291 jump
for W in z2 z2low; do
  O=$HERE/${W}_D1291
  grep -q "^  converged" $O/jump/jump.log && continue
  [ ! -e $O/jump2 ] || { echo "$O/jump2 exists"; continue; }
  mkdir -p $O/jump2
  say $O "held solve goes on from its saved state, --it_max 30, threads $T commit $C"
  timeout 3600 $PY -u form_s.py jump $O/jump2 --D 1291 --states_s $O/jump/jump_s_D1291.0000.npz --deg 0 --held 1 --mob 8.0 --ks 1954 --kc 220 \
    --delta fit --tol 1e-300 --it_max 30 --own 1 --threads $T --commit $C > $O/jump2/jump.log 2>&1
  say $O "jump2 rc $?"
  grep -q "^  converged" $O/jump2/jump.log && gate $O jump2
done
echo "z2_cont end $(date -u '+%m-%d %H:%M:%S')"
exit
}
