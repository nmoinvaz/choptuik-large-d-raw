#!/bin/bash
# #1326: the walk of a new solution down from its state at D 1291 (raw I1326-win2's walk.sh, every solve with --jac qq
# --res od --own 1). Each point: the held solve, then harmonics 5-11 released, then harmonic 13. Until harmonic 13 has been
# released once, it is kept only where its first step is below 1e-8; otherwise the point is taken with it held. At D 250
# and below there is no held solve and harmonic 3 is released first. A point that fails is tried once more from half the
# step in 1/(D - 2).
#     walk_own.sh WHICH IN.json THREADS CAP_HOURS D [D ...]     in walk_<WHICH>/D<D>/; env HP, PY, START
# START may be a comma list of solved states, START_D the D of the last one (set, the walk goes on in the same folder). RESUME, a state at the first D with harmonic 11
# released, goes on from harmonic 13 there. The releases use --tol 1e-44: at 1e-30 a residual of 1.8e-37 counted as small and
# release_ls's Delta floor rule left Z1's harmonic 11 at D 896 unreleased.
{
W=$1; IN=$2; T=$3; CAP=$4; shift 4
HERE=$(cd "$(dirname "$0")" && pwd)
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
  local KS DF P X F S0 HS SETTLE=""
  D=$1
  P=$O/D$D
  if [ -n "${RESUME:-}" ]; then F=$RESUME; RESUME=; DF=$($PY -c "print(f'{$D:.4f}')"); finish; return; fi
  KS=$($PY -c "import math; k = math.ceil(1.5 * ($D - 2)) + 20; print(max(k, 504) if $D < 300 else k)"); DF=$($PY -c "print(f'{$D:.4f}')")
  mkdir -p $P
  $PY $HP/second_walk.py $IN $P/guess.npz --D=$D --states=$ST >> $O/run.log 2>&1 || return 1
  if $PY -c "import sys; sys.exit(0 if $D <= 250 else 1)"; then
    S0=$P/guess.npz; HS=3,5,7,9,11; SETTLE="--settle 1"
    # no held solve here sets ks, so the releases would keep the last state's shorter series
    $PY -B -c "import sys; sys.path.insert(0,'$HP'); from octo_corrector import load_o, save_o; z,m=load_o('$S0'); m['ks']=max(m['ks'],$KS); save_o('$S0',z,m); print('ks',m['ks'])" >> $O/run.log 2>&1 || return 1
  else
    timeout $(left) $PY -u form_s.py jump $P --D $D --states_s $P/guess.npz --deg 0 --held 1 --mob 8 --ks $KS --kc 220 --delta fit \
      --tol 1e-26 --it_max 20 --own 1 --jac qq --res od --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
    S0=$P/jump_s_D$DF.npz; HS=5,7,9,11
    grep -q "^  converged" $P/jump.log || { say "D $D: the held solve did not converge"; return 1; }
    say "D $D held $(grep '^  converged' $P/jump.log | grep -oE 'Delta [0-9.]+')"
  fi
  rel $S0 $P/rls $HS $SETTLE || return 1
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
