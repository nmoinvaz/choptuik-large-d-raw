#!/bin/bash
# D 262 and D 240 stalled in near250.sh from states at D >= 300. The same solves from the states at D 300, 275 and 250. usage: near262.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/near262; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
W=$HERE/walk3_second
NEAR=$W/D300/release_ls_h13_D300.0000.npz,$HERE/near250/D275/release_ls_h13_D275.0000.npz,$W/D250/release_ls_h11_D250.0000.npz
{ echo "forecast, written before the first solve."
  echo "(a) only the start was poor: D 262 converges from its neighbors in at most 6 steps, Delta within 1e-6 of the start's, and harmonic 13's first step is below 5e-7"
  echo "(b) the equations are nearly singular between 250 and 275: D 262 stalls again near |F| 1e-13 with lam below 0.1, or its Delta is more than 1e-5 from the start's"
  echo "(c) D 262 converges but harmonic 13's first step is above 5e-7: the trouble is harmonic 13's own and starts between 275 and 250"; } > $O/forecast.txt
say "start near262 threads $T cap $2 min commit $C"
point() { # D tag states
  local D=$1 P=$O/$2 DF KS; mkdir -p $P; DF=$($PY -c "print(f'{$D:.4f}')"); KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)")
  PYTHONPATH=$HP $PYG $HERE/second_walk.py $HERE/inputs/second.json $P/guess.npz --D=$D --states=$3 > $P/guess.log 2>&1 || { say "$2: no start"; return; }
  timeout $CAP $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
    --tol 1e-26 --it_max 24 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
  say "$2: $(tr -d '\r' < $P/guess.log | cut -c1-120) | held: $(grep -c '^  it [0-9]*: ' $P/jump.log) steps, $(grep -E '^  (NOT )?converged' $P/jump.log | cut -c1-90)"
  grep -q "^  converged" $P/jump.log || return
  timeout $CAP $PY -u form_s.py release_ls $P/jump_s_D$DF.npz $P --harm 5,7,9,11,13 --kmax 13 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  local rc=$?; say "$2: ks $KS rc $rc | $(grep -hE '^    h13 outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-90 | tr '\n' ';') | released: $(grep -cE '^  h[0-9]+ outer .*: released' $P/rls.log) of 5"
}
point 262 D262 $NEAR; point 240 D240 $NEAR
say "end near262"
exit
}
