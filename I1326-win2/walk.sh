#!/bin/bash
# A solution walked down in D from its state at D 1291: at each D a start from the states solved so far (second_walk.py), the held
# solve, then, at a D written with an r (896r) or where the full system's first-order step at the held solution moves Delta by more
# than 1e-7, harmonics 5-13 released with the double-double Jacobian, in OUT/walk_<which>/D<D>/.
#     walk.sh WHICH THREADS CAP_HOURS D[r] [D[r] ...]        WHICH known: each Delta is compared with delta_all.csv (bar 1e-7)
# A point that fails is tried once more from half the step in 1/(D - 2); a second failure stops the walk.
{
W=$1; T=$2; CAP=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)
O=$HERE/walk_$W; [ ! -e "$O/run.log" ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD); END=$(( $(date +%s) + CAP * 3600 ))
ST=${START:-$HERE/${W}_D1291/rls13/release_ls_h13_D1291.0000.npz}; LAST=${START_D:-1291}      # START, START_D, XF: for tests
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
say "start walk $W threads $T cap $CAP h commit $C points $*"
point() {
  local D=${1%r} P=$O/D${1%r} KS DF X
  KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)"); DF=$($PY -c "print(f'{$D:.4f}')")
  mkdir -p $P
  PYTHONPATH=$HP ${PYG:-$PY} $HERE/second_walk.py $HERE/inputs/$W.json $P/guess.npz --D=$D --states=$ST >> $O/run.log 2>&1 || return 1
  timeout $(left) $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
    --tol 1e-26 --it_max 8 --threads $T --disc 0 --ham 0 --commit $C ${XF:-} > $P/jump.log 2>&1
  grep -q "^  converged" $P/jump.log || { say "D $D: the held solve did not converge"; return 1; }
  say "D $D held $(grep '^  converged' $P/jump.log | grep -oE 'Delta [0-9.]+')"
  X=$P/jump_s_D$DF.npz
  if [ "$1" = "$D" ] && $PY $HERE/walk_line.py $HP small $X; then
    $PY $HERE/walk_line.py $HP $W $X >> $O/run.log 2>&1 || { say "STOP: the known solution misses its bar at D $D"; exit 2; }
    ST=$ST,$X; LAST=$D; say "D $D: solved with harmonics 5-13 held"; return 0
  fi
  timeout $(left) $PY -u form_s.py release_ls $P/jump_s_D$DF.npz $P --harm 5,7,9,11,13 --kmax 13 --jac dd --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C ${XF:-} > $P/rls.log 2>&1
  [ -s $P/release_ls_h13_D$DF.npz ] || { say "D $D: not every harmonic is released"; return 1; }
  $PY $HERE/walk_line.py $HP $W $P/release_ls_h13_D$DF.npz >> $O/run.log 2>&1 || { say "STOP: the known solution misses its bar at D $D"; exit 2; }
  ST=$ST,$P/release_ls_h13_D$DF.npz; LAST=$D; say "D $D: solved with harmonics 5-13 released"
}
for D in "$@"; do
  [ $(left) -gt 0 ] || { say "STOP: time cap"; exit 2; }
  point $D && continue
  A=${D%r}; H=$($PY -c "print(round(2 + 2 / (1 / ($LAST - 2) + 1 / ($A - 2)), 1))")
  say "D $D: tried again from D $H"
  point ${H}r || { say "STOP: no step to D $H either"; exit 2; }
  mv $O/D$A $O/D${A}_first; point $D || { say "STOP: D $D fails twice"; exit 2; }
done
say "end: all points solved"
exit
}
