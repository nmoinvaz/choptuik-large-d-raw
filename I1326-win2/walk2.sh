#!/bin/bash
# the second solution's walk again from D 747 down, every harmonic released with a quad-double Jacobian. A point counts only if
# rls.log says "released" for each of 5-13. usage: walk2.sh THREADS CAP_HOURS D...
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; END=$(( $(date +%s) + $2 * 3600 )); shift 2
O=$HERE/walk2_second; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
ST=$HERE/second_D1291/rls13/release_ls_h13_D1291.0000.npz,$HERE/walk_second/D896/release_ls_h13_D896.0000.npz
say "start walk2 second threads $T commit $C points $* jacobian qd"
rel() { # state folder harmonics
  timeout $(left) $PY -u form_s.py release_ls $1 $2 --harm $3 --kmax 13 --jac qd --res od --tol 1e-30 --tol_h 1e-24 --ddelta 1e-14 \
    --threads $T --outer 8 --inner_chord 0 --commit $C > $2/rls.log 2>&1
  local h; for h in ${3//,/ }; do grep -qE "^  h$h outer .*: released" $2/rls.log || { say "STOP: harmonic $h is not released in $2"; exit 2; }; done
}
for D in "$@"; do
  P=$O/D$D; mkdir -p $P; DF=$($PY -c "print(f'{$D:.4f}')"); KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)")
  if [ $D = 747 ]; then
    cp $HERE/walk_second/D747/jump_s_D$DF.npz $P/
  else
    PYTHONPATH=$HP $PYG $HERE/second_walk.py $HERE/inputs/second.json $P/guess.npz --D=$D --states=$ST >> $O/run.log 2>&1 || { say "STOP: no start at D $D"; exit 2; }
    timeout $(left) $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
      --tol 1e-26 --it_max 16 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
    grep -q "^  converged" $P/jump.log || { say "STOP: the held solve did not converge at D $D"; exit 2; }
  fi
  rel $P/jump_s_D$DF.npz $P 5,7,9,11,13
  $PY $HERE/walk_line.py $HP second $P/release_ls_h13_D$DF.npz >> $O/run.log 2>&1
  ST=$ST,$P/release_ls_h13_D$DF.npz; say "D $D: every harmonic released"
done
say "end: all points solved"
exit
}
