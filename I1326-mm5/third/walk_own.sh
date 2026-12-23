#!/bin/bash
# #1326: raw I1326-win2's walk.sh for a new solution, from its state at D 1291, with form_s.py --own 1 and walk3.sh's release
# settings, every release with --jac qq; a held solve whose Delta gain passes 1e16 goes on with --jac qq. At a D written with an r (896r), or where the full system's first-order step at
# the held solution moves Delta by more than 1e-7, harmonics 5-13 are released. At D 250 and below harmonic 3 is released in its
# own step, from the start itself (h3first.sh). A point that fails is tried once more from half the step in 1/(D - 2).
#     walk_own.sh WHICH IN.json THREADS CAP_HOURS D[r] [D[r] ...]        in OUT/walk_<WHICH>/D<D>/; env HP, PY
{
W=$1; IN=$2; T=$3; CAP=$4; shift 4
HERE=$(cd "$(dirname "$0")" && pwd)
O=$HERE/walk_$W; [ ! -e "$O/run.log" ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD); END=$(( $(date +%s) + CAP * 3600 ))
ST=$HERE/${W}_D1291/rls13/release_ls_h13_D1291.0000.npz; LAST=1291
[ -s $ST ] || { echo "no state at D 1291"; exit 1; }
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
say "start walk $W inputs $(basename $IN) threads $T cap $CAP h commit $C points $*"
rel() { # state folder harmonics extra...
  local S0=$1 P=$2 HS=$3 h; shift 3
  timeout $(left) $PY -u form_s.py release_ls $S0 $P --harm $HS --kmax 13 --jac qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --it_in 20 --own 1 --threads $T --outer 8 --inner_chord 0 --commit $C "$@" > $P/rls.log 2>&1
  for h in ${HS//,/ }; do grep -qE "^  h$h outer .*: released" $P/rls.log || { say "D $D: harmonic $h is not released"; return 1; }; done
}
point() {
  local D=${1%r} P KS DF X
  P=$O/D$D; KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)"); DF=$($PY -c "print(f'{$D:.4f}')")
  mkdir -p $P
  $PY $HP/second_walk.py $IN $P/guess.npz --D=$D --states=$ST >> $O/run.log 2>&1 || return 1
  if $PY -c "import sys; sys.exit(0 if $D <= 250 else 1)"; then
    cp $P/guess.npz $P/start.npz
    rel $P/start.npz $P 3,5,7,9,11,13 || return 1
  else
    timeout $(left) $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
      --tol 1e-26 --it_max 20 --own 1 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
    X=$P/jump_s_D$DF.npz
    if $PY -c "import json, sys; sys.exit(0 if max(r.get('gain', 0) for r in map(json.loads, open('$P/jump_s.jsonl'))) > 1e16 else 1)"; then
      cp $X $P/dd_state.npz; mv $P/jump.log $P/jump_dd.log
      say "D $D: held gain over 1e16, goes on with --jac qq"
      timeout $(left) $PY -u form_s.py jump $P/qq --D $D --states_s $P/dd_state.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
        --tol 1e-26 --it_max 20 --own 1 --jac qq --res od --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
      X=$P/qq/jump_s_D$DF.npz
    fi
    grep -q "^  converged" $P/jump.log || { say "D $D: the held solve did not converge"; return 1; }
    say "D $D held $(grep '^  converged' $P/jump.log | grep -oE 'Delta [0-9.]+')"
    if [ "$1" = "$D" ] && $PY $HERE/walk_line.py $HP small $X; then
      $PY $HERE/walk_line.py $HP $W $X >> $O/run.log 2>&1
      ST=$ST,$X; LAST=$D; say "D $D: solved with harmonics 5-13 held"; return 0
    fi
    rel $X $P 5,7,9,11,13 || return 1
  fi
  $PY $HERE/walk_line.py $HP $W $P/release_ls_h13_D$DF.npz >> $O/run.log 2>&1
  ST=$ST,$P/release_ls_h13_D$DF.npz; LAST=$D; say "D $D: solved with harmonics 5-13 released"
}
for D in "$@"; do
  [ $(left) -gt 0 ] || { say "STOP: time cap"; exit 2; }
  point $D && continue
  A=${D%r}; H=$($PY -c "print(round(2 + 2 / (1 / ($LAST - 2) + 1 / ($A - 2)), 1))")
  say "D $A: tried again from D $H"
  point ${H}r || { say "STOP: no step to D $H either"; exit 2; }
  mv $O/D$A $O/D${A}_first; point $D || { say "STOP: D $A fails twice"; exit 2; }
done
say "end: all points solved"
exit
}
