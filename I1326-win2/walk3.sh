#!/bin/bash
# the second solution's walk from D 519 down: harmonics 5 and 7 with the quad-double Jacobian solved in double-double, 9, 11 and 13
# with it solved in quad-double (qq). D 519 goes on from walk2's released h9 state. A point counts only if rls.log says "released"
# for each harmonic. usage: walk3.sh THREADS CAP_HOURS D...
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; END=$(( $(date +%s) + $2 * 3600 )); shift 2
O=$HERE/walk3_second; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
ST=$HERE/second_D1291/rls13/release_ls_h13_D1291.0000.npz,$HERE/walk_second/D896/release_ls_h13_D896.0000.npz,$HERE/walk2_second/D747/release_ls_h13_D747.0000.npz
{ echo "forecast, written before the first solve (D 519):"
  echo "- harmonic 11's second step is below 1e-12 (walk2 with the double-double solve: 2.5e-9 after 1.4e-9); refuted if it is above 1e-10"
  echo "- h13/h1: 9.3e-7 at D 519 (8.5e-7 to 1.0e-6), 2.0e-6 at D 250 (1.6e-6 to 2.4e-6)"
  echo "- Delta within 1e-7 of the first walk's at 519, 360, 300; 1.56308622 within 2e-7 at D 250"; } > $O/forecast.txt
say "start walk3 second threads $T commit $C points $* jacobian qd, 9 11 13 solved in qd"
rel() { # state folder harmonics
  timeout $(left) $PY -u form_s.py release_ls $1 $2 --harm $3 --kmax 13 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 --tol_h 1e-24 \
    --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $2/rls.log 2>&1
  local h; for h in ${3//,/ }; do grep -qE "^  h$h outer .*: released" $2/rls.log || { say "STOP: harmonic $h is not released in $2"; exit 2; }; done
}
for D in "$@"; do
  P=$O/D$D; mkdir -p $P; DF=$($PY -c "print(f'{$D:.4f}')"); KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)")
  if [ $D = 519 ]; then
    cp $HERE/walk2_second/D519/release_ls_h9_D$DF.npz $P/start_h9.npz; rel $P/start_h9.npz $P 11,13
  else
    PYTHONPATH=$HP $PYG $HERE/second_walk.py $HERE/inputs/second.json $P/guess.npz --D=$D --states=$ST >> $O/run.log 2>&1 || { say "STOP: no start at D $D"; exit 2; }
    timeout $(left) $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
      --tol 1e-26 --it_max 16 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
    grep -q "^  converged" $P/jump.log || { say "STOP: the held solve did not converge at D $D"; exit 2; }
    rel $P/jump_s_D$DF.npz $P 5,7,9,11,13
  fi
  $PY $HERE/walk_line.py $HP second $P/release_ls_h13_D$DF.npz >> $O/run.log 2>&1
  ST=$ST,$P/release_ls_h13_D$DF.npz; say "D $D: every harmonic released"
done
say "end: all points solved"
exit
}
