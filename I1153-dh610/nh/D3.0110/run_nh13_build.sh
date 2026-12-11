#!/bin/bash
# #1153 D 3.0110 (t5, 11 Dec 06:05 UTC): the two starts. (a) the parabola through 3.01125r, 3.0115r, 3.0120r with --hold_k 60; (b) the cubic through those and
# 3.0125r (--z4) with the same hold. Controls on (a) first (sign and zero must exit 1; the plain parabola --hold_k 0 must give a far larger start), then the
# builds, then jac_diag --blocks_only on each start and on (b)'s state on (a)'s chart. No solve.
# systemd-run --user --unit=i1153nh13b bash run_nh13_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.0110
PY=$HOME/Source/venv-1153/bin/python3
T=10
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "build start, rev $(git rev-parse --short=8 HEAD) (+ working tree), threads $T"
Z1=$R/D3.01125/nh31125r_D3.011250_M320.npz; Z2=$R/D3.0115/nh3115r_D3.0115_M320.npz; Z3=$R/D3.0120/nh3120r_D3.0120_M320.npz; Z4=$R/D3.0125/nh3125r_D3.0125_M320.npz
for z in $Z1 $Z2 $Z3 $Z4; do [ -e $z ] || { log "missing $z"; exit 3; }; done
B="nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0110 --threads $T --delta0 quad --refs $LIVE-push"
for mu in sign zero; do
  [ -e $O/nh3110_${mu}_build.out ] && continue
  $B --tag nh3110_$mu --mutate $mu --hold_k 60 > $O/nh3110_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
if [ ! -e $O/nh3110p_build.out ]; then
  $B --tag nh3110p --hold_k 0 > $O/nh3110p_build.out 2>&1
  rc=$?; log "plain parabola control rc $rc (must be 0, start far above the held one)"
  grep -q "kernel on the new chart" $O/nh3110p_build.out || { log "plain control printed no start: stop"; exit 6; }
fi
$B --tag nh3110 --hold_k 60 > $O/nh3110_build.out 2>&1
rc=$?; log "build (a) rc $rc"
[ $rc = 0 ] || exit $rc
$B --tag nh3110c --hold_k 60 --z4 $Z4 > $O/nh3110c_build.out 2>&1
rc=$?; log "build (b) cubic rc $rc"
exit $rc
