#!/bin/bash
# dh610's build_point_main.sh (I1153-dh610/nh/frontier) on mm5's paths: venv-1274, worktree choptuik-1153m (b9389911), refs raw-1274.
# usage: bash build.sh OUT TAG D Z1 Z2 Z3 [THREADS]   (Z1 the nearest D). Controls sign and zero must exit 1, the plain parabola must print a start.
set -u
OUT=$1; TAG=$2; D=$3; Z1=$4; Z2=$5; Z3=$6; T=${7:-10}
REFS=$HOME/Source/raw-1274
PY=$HOME/Source/venv-1274/bin/python
mkdir -p $OUT
cd $HOME/Source/choptuik-1153m/hp || exit 1
log() { echo "$(date -u '+%F %T') UTC $*" >> $OUT/run.out; }
log "build start D $D tag $TAG, rev $(git rev-parse --short=8 HEAD), threads $T"
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
for mu in sign zero; do
  [ -e $OUT/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -B -u i1153/march_rn.py --build $OUT $Z1 $Z2 $Z3 $D --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --refs $REFS > $OUT/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
if [ ! -e $OUT/${TAG}p_build.out ]; then
  nice -n 10 $PY -B -u i1153/march_rn.py --build $OUT $Z1 $Z2 $Z3 $D --tag ${TAG}p --threads $T --delta0 quad --hold_k 0 \
    --refs $REFS > $OUT/${TAG}p_build.out 2>&1
  rc=$?; log "plain parabola control rc $rc (must be 0, start far above the held one)"
  grep -q "kernel on the new chart" $OUT/${TAG}p_build.out || { log "plain control printed no start: stop"; exit 6; }
fi
nice -n 10 $PY -B -u i1153/march_rn.py --build $OUT $Z1 $Z2 $Z3 $D --tag $TAG --threads $T --delta0 quad --hold_k 60 --refs $REFS \
  > $OUT/${TAG}_build.out 2>&1
rc=$?; log "build rc $rc"
exit $rc
