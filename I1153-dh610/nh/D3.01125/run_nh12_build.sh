#!/bin/bash
# #1153 D 3.01125 (t5, 10 Dec 19:38 and 21:20 UTC): the build with the H0 predictor: the parabola for everything, the harmonics k >= 60 of a_h and
# m_h held at Z1 (--hold_k 60). Controls: sign and zero (each must exit 1, with the hold on) and the plain parabola (--hold_k 0, must
# give a far larger start than the held build). Then the build; its HOLD check requires Delta0 bit for bit the parabola's. No solve.
# systemd-run --user --unit=i1153nh12b bash run_nh12_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.01125
PY=$HOME/Source/venv-1153/bin/python3
T=10
TAG=nh31125
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "build start, rev $(git rev-parse --short=8 HEAD), threads $T"
Z1=$R/D3.0115/nh3115r_D3.0115_M320.npz; Z2=$R/D3.0120/nh3120r_D3.0120_M320.npz; Z3=$R/D3.0125/nh3125r_D3.0125_M320.npz
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01125 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
if [ ! -e $O/nh31125p_build.out ]; then
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01125 --tag nh31125p --threads $T --delta0 quad --hold_k 0 \
    --refs $LIVE-push > $O/nh31125p_build.out 2>&1
  rc=$?; log "plain parabola control rc $rc (must be 0, start far above the held one)"
  grep -q "kernel on the new chart" $O/nh31125p_build.out || { log "plain control printed no start: stop"; exit 6; }
fi
nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01125 --tag $TAG --threads $T --delta0 quad --hold_k 60 --refs $LIVE-push > $O/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
