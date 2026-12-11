#!/bin/bash
# #1153 D 3.01075 (t5, 11 Dec 08:43 UTC): the build with the H0 predictor (the parabola for everything, the harmonics k >= 60 of a_h and m_h held at Z1, --hold_k 60)
# through 3.0110r, 3.01125r and 3.0115r. Controls: sign and zero (each must exit 1) and the plain parabola (--hold_k 0, must give a far larger start than the held build).
# Then the build; its HOLD check requires Delta0 bit for bit the parabola's. No solve.
# systemd-run --user --unit=i1153nh14b bash run_nh14_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.01075
PY=$HOME/Source/venv-1153/bin/python3
T=10
TAG=nh31075
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "build start, rev $(git rev-parse --short=8 HEAD), threads $T"
Z1=$R/D3.0110/nh3110r_D3.0110_M320.npz; Z2=$R/D3.01125/nh31125r_D3.011250_M320.npz; Z3=$R/D3.0115/nh3115r_D3.0115_M320.npz
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01075 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
if [ ! -e $O/${TAG}p_build.out ]; then
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01075 --tag ${TAG}p --threads $T --delta0 quad --hold_k 0 \
    --refs $LIVE-push > $O/${TAG}p_build.out 2>&1
  rc=$?; log "plain parabola control rc $rc (must be 0, start far above the held one)"
  grep -q "kernel on the new chart" $O/${TAG}p_build.out || { log "plain control printed no start: stop"; exit 6; }
fi
nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.01075 --tag $TAG --threads $T --delta0 quad --hold_k 60 --refs $LIVE-push > $O/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
