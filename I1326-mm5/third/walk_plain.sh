#!/bin/bash
# #1326: the walk of the third solution below D 250, as walk_own.sh but each start is the polynomial in 1/(D - 2) through the
# solved states themselves, all eight parts (second_walk.py --plain=1; the double-precision field left |F| 4e-6), and
# harmonics 3 to 11 are released from it with --settle 0. A point that fails is tried once more from half the step.
#     walk_plain.sh WHICH IN.json THREADS CAP_HOURS D [D ...]     in walk_<WHICH>/D<D>/; env HP, PY, START (solved states), START_D, DEG
{
W=$1; IN=$2; T=$3; CAP=$4; shift 4
HERE=$(cd "$(dirname "$0")" && pwd)
FC=${FC:-$HOME/Source/out-1326t/forecast.md}
O=$HERE/walk_$W; [ -n "${RESUME:-}${START_D:-}" ] || [ ! -e "$O/run.log" ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD); END=$(( $(date +%s) + CAP * 3600 ))
ST=${START:-$HERE/${W}_D1291/rls/release_ls_h11_D1291.0000.npz}; LAST=${START_D:-1291}; FREE13=0
for F in ${ST//,/ }; do [ -s $F ] || { echo "no state $F"; exit 1; }; done
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
say "start walk $W inputs $(basename $IN) threads $T cap $CAP h commit $C points $*"
REL="--kmax 13 --jac qq --res od --tol 1e-44 --tol_h 1e-24 --ddelta 1e-14 --it_in 20 --own 1 --threads $T --outer 8 --inner_chord 0 --commit $C"
rel() { # state folder harmonics extra...
  local S0=$1 P=$2 HS=$3 h; shift 3
  mkdir -p $P
  timeout $(left) $PY -u form_s.py release_ls $S0 $P --harm $HS $REL "$@" > $P/rls.log 2>&1
  for h in ${HS//,/ }; do grep -qE "^  h$h outer .*: released" $P/rls.log || { say "D $D: harmonic $h is not released"; return 1; }; done
}
h13() { # state folder: 0 released, 1 not released, 2 left held by the 1e-8 rule
  local S0=$1 P=$2 TP X
  mkdir -p $P
  timeout $(left) $PY -u form_s.py release_ls $S0 $P --harm 13 $REL > $P/rls.log 2>&1 &
  TP=$!
  if [ $FREE13 = 0 ]; then
    wait-arriba log $P/rls.log -p 'h13 outer 0: target' --existing --while-pid $TP --timeout 2h > /dev/null 2>&1
    X=$(grep -m1 -oE 'harmonic-13 step [0-9.e+-]+' $P/rls.log | awk '{print $NF}')
    say "D $D: harmonic 13's first step ${X:-none}"
    [ -n "$X" ] || { kill $TP 2>/dev/null; wait $TP; return 1; }
    $PY -c "import sys; sys.exit(0 if float('$X') < 1e-8 else 1)" || { kill $TP; wait $TP; return 2; }
  fi
  wait $TP
  grep -qE "^  h13 outer .*: released" $P/rls.log
}
point() {
  local KS DF F rc
  D=$1
  P=$O/D$D
  KS=$($PY -c "import math; print(max(504, math.ceil(1.5 * ($D - 2)) + 20))"); DF=$($PY -c "print(f'{$D:.4f}')")
  mkdir -p $P
  $PY $HP/second_walk.py $IN $P/guess.npz --D=$D --states=$ST --deg=${DEG:-5} --plain=1 >> $O/run.log 2>&1 || return 1
  # no held solve here sets ks, so the releases would keep the last state's shorter series
  $PY -B -c "import sys; sys.path.insert(0,'$HP'); from octo_corrector import load_o, save_o; z,m=load_o('$P/guess.npz'); m['ks']=max(m['ks'],$KS); save_o('$P/guess.npz',z,m); print('ks',m['ks'])" >> $O/run.log 2>&1 || return 1
  $PY $HERE/walk_fc.py forecast $HP $IN $P $D $ST > $P/forecast.txt 2>> $O/run.log || return 1
  cat $P/forecast.txt >> $O/run.log; cat $P/forecast.txt >> $FC
  rel $P/guess.npz $P/rls 3,5,7,9,11 --settle 0; rc=$?
  say "D $D: start |F| $(grep -m1 -oE 'h3 outer 0: target \|F\| [0-9.e+-]+' $P/rls/rls.log | awk '{print $NF}')"
  [ $rc = 0 ] || return 1
  F=$P/rls/release_ls_h11_D$DF.npz
  finish
}
finish() { # harmonic 13 from $F, then the point's line and state
  local rc H11=$F # later guesses use the harmonic 11 states, so that all have the same harmonics free
  h13 $F $P/h13; rc=$?
  if [ $rc = 0 ]; then
    F=$P/h13/release_ls_h13_D$DF.npz; FREE13=1
  elif [ $rc = 1 ] && [ $FREE13 = 1 ]; then
    say "D $D: harmonic 13 is not released"; return 1
  fi
  $PY $HERE/walk_line.py $HP $W $F >> $O/run.log 2>&1
  ST=$ST,$H11; LAST=$D
  say "D $D: solved, harmonic 13 $([ $rc = 0 ] && echo released || echo held) state ${F#$HERE/}"
  $PY $HERE/walk_fc.py score $HP $P $F > $P/score.txt 2>> $O/run.log; rc=$?
  cat $P/score.txt >> $O/run.log; cat $P/score.txt >> $FC
  [ $rc = 0 ] || { say "STOP: D $D: the score's exit code is $rc"; exit 3; }
}
for A in "$@"; do
  [ $(left) -gt 0 ] || { say "STOP: time cap"; exit 2; }
  point $A && continue
  H=$($PY -c "print(round(2 + 2 / (1 / ($LAST - 2) + 1 / ($A - 2)), 1))")
  say "D $A: tried again from D $H"
  point $H || { say "STOP: no step to D $H either"; exit 2; }
  mv $O/D$A $O/D${A}_first; point $A || { say "STOP: D $A fails twice"; exit 2; }
done
say "end: all points solved"
exit
}
