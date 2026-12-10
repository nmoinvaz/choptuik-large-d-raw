#!/bin/bash
# #1153 D 3.0145 (t5, 10 Dec 14:22 UTC): the sign and zero control builds (each must exit 1), then the build from the quad predictor
# through the three newest half-node states. No solve. systemd-run --user --unit=i1153nh5b bash run_nh5_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.0145
PY=$HOME/Source/venv-1153/bin/python3
T=10
TAG=nh3145
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "build start, rev $(git rev-parse --short=8 HEAD), threads $T"
Z1=$R/D3.015/nh3150r_D3.0150_M320.npz; Z2=$R/nhr_D3.0155_M320.npz; Z3=$R/nhr_D3.0160_M320.npz
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0145 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.0145 --tag $TAG --threads $T --delta0 quad --refs $LIVE-push > $O/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
