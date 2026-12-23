#!/bin/bash
# why harmonic 13 is not released at D 250 (walk3): the same solve at D 275, 262 and 240, and at D 250 with a longer horizon series.
# Every point starts from the released states at D 747, 519, 360 and 300. usage: near250.sh THREADS CAP_MIN_PER_POINT
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/near250; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
W=$HERE/walk3_second
ST=$HERE/walk2_second/D747/release_ls_h13_D747.0000.npz,$W/D519/release_ls_h13_D519.0000.npz,$W/D360/release_ls_h13_D360.0000.npz,$W/D300/release_ls_h13_D300.0000.npz
{ echo "forecast, written before the first solve. Known first steps of harmonic 13: D 360 1.3e-7, D 300 5.0e-8, D 250 2.2e-5"
  echo "(a) the 13-harmonic system is nearly singular near D 250: the first step grows toward 250 from both sides, at least 5e-7 at 275 or 240 and 2e-6 at 262"
  echo "(b) a matter of the horizon series' length: D 250 with 1.3 times the terms has a first step below 5e-7"
  echo "(c) neither: 275, 262 and 240 are all below 5e-7 and are released, and 250 fails again"; } > $O/forecast.txt
say "start near250 threads $T cap $2 min commit $C"
point() { # D tag ks_factor
  local D=$1 P=$O/$2 DF KS; mkdir -p $P; DF=$($PY -c "print(f'{$D:.4f}')"); KS=$($PY -c "import math; print(math.ceil($3 * 1.5 * ($D - 2)) + 20)")
  PYTHONPATH=$HP $PYG $HERE/second_walk.py $HERE/inputs/second.json $P/guess.npz --D=$D --states=$ST > $P/guess.log 2>&1 || { say "$2: no start"; return; }
  timeout $CAP $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
    --tol 1e-26 --it_max 16 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
  grep -q "^  converged" $P/jump.log || { say "$2: the held solve did not converge"; return; }
  timeout $CAP $PY -u form_s.py release_ls $P/jump_s_D$DF.npz $P --harm 5,7,9,11,13 --kmax 13 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  local rc=$?; say "$2: ks $KS rc $rc | $(grep -hE '^    h13 outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-75 | tr '\n' ';') | released: $(grep -cE '^  h[0-9]+ outer .*: released' $P/rls.log) of 5 | $(tail -1 $P/rls.log | cut -c1-150)"
}
point 275 D275 1 & point 240 D240 1 & wait
point 262 D262 1 & point 250 D250k 1.3 & wait
say "end near250"
exit
}
