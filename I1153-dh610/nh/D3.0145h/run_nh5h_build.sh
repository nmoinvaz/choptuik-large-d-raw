#!/bin/bash
# #1153 D 3.0145 (t5, 10 Dec 14:33 UTC): the build with the H0 predictor: the parabola for everything, the harmonics k >= 60 of a_h and
# m_h held at Z1 (--hold_k 60). Controls: sign and zero (each must exit 1, with the hold on) and the plain parabola (--hold_k 0, must
# reproduce the 15.5 start). Then the build; its HOLD check requires Delta0 bit for bit the parabola's. No solve.
# systemd-run --user --unit=i1153nh5hb bash run_nh5h_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.0145h
PY=$HOME/Source/venv-1153/bin/python3
T=10
TAG=nh3145h
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "build start, rev $(git rev-parse --short=8 HEAD), threads $T"
Z1=$R/D3.015/nh3150r_D3.0150_M320.npz; Z2=$R/nhr_D3.0155_M320.npz; Z3=$R/nhr_D3.0160_M320.npz
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0145 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
if [ ! -e $O/nh3145p_build.out ]; then
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0145 --tag nh3145p --threads $T --delta0 quad --hold_k 0 \
    --refs $LIVE-push > $O/nh3145p_build.out 2>&1
  rc=$?; log "plain parabola control rc $rc (must be 0 with |F| 1.55e+01)"
  grep -q "kernel on the new chart.*|F| 1.55[0-9]e+01" $O/nh3145p_build.out || { log "plain control did not give 15.5: stop"; exit 6; }
fi
nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0145 --tag $TAG --threads $T --delta0 quad --hold_k 60 --refs $LIVE-push > $O/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
