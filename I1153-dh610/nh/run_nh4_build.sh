#!/bin/bash
# #1153 step 4 (t5, 10 Dec 08:23 UTC): replan the three nh states at tol 1e-20 (zero Newton calls, as the march's own replans and the
# q run's Z1), the sign and zero control builds (each must exit 1), then the build of D 3.0150 from the quad predictor. No solve.
# systemd-run --user --unit=i1153nh4b bash run_nh4_build.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/nh
O=$R/D3.015
PY=$HOME/Source/venv-1153/bin/python3
T=10
TAG=nh3150
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "step 4 build start, rev $(git rev-parse --short=8 HEAD), threads $T"
for d in 3.0155 3.0160 3.0170; do
  Z=$R/nhr_D${d}_M320.npz
  [ -e $Z ] && continue
  nice -n 10 $PY -u i1153/pilot.py $R/nh_D${d}_M320.npz $R --replan --tag nhr --threads $T --tol 1e-20 > $O/replan_$d.out 2>&1
  log "replan $d rc $?"
  [ -e $Z ] || { log "no replanned $d"; exit 4; }
done
Z1=$R/nhr_D3.0155_M320.npz; Z2=$R/nhr_D3.0160_M320.npz; Z3=$R/nhr_D3.0170_M320.npz
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.015 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.015 --tag $TAG --threads $T --delta0 quad --refs $LIVE-push > $O/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
