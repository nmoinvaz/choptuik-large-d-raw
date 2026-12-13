#!/bin/bash
# #1153 frontier point: the pilot from the built start (no --junk; it_max 8, floor_cut 10, gate 1e-3 after 3 calls, 6 h), then at convergence
# a full replan (--replan --replan_all) and its re-convergence. Run only after the start |F| passed the gate (1.5e-2).
# usage: bash pilot_point.sh OUT TAG D [THREADS]   (start OUT/<TAG>s_D*_M320.npz, the one file the build wrote)
set -u
OUT=$1; TAG=$2; D=$3; T=${4:-16}
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nhf/hp || exit 1
START=$(ls $OUT/${TAG}s_D*_M320.npz) || exit 3
[ $(echo "$START" | wc -l) = 1 ] || { echo "not one start file: $START"; exit 3; }
echo "$(date -u '+%F %T') UTC pilot start D $D tag $TAG, rev $(git rev-parse --short=8 HEAD), threads $T, hard stop in 21600 s" >> $OUT/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $START $OUT --it_max 8 --tag $TAG --threads $T --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $OUT/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC pilot end rc $rc" >> $OUT/pilot.out
CONV=$(ls $OUT/${TAG}_D*_M320.json 2>/dev/null | head -1)
[ -n "$CONV" ] && grep -q '"converged": true' $CONV || exit $rc
echo "$(date -u '+%F %T') UTC full replan start, main kernel, rev $(git -C $HOME/Source/choptuik-main rev-parse --short=9 HEAD)" >> $OUT/replan.out
cd $HOME/Source/choptuik-main/hp || exit 1
timeout 21600 nice -n 10 $HOME/Source/venv-main/bin/python3 -u i1153/pilot.py ${CONV%.json}.npz $OUT --replan --replan_all --tol_step 1e-32 --hmax 0.05 --tag ${TAG}r \
  --threads $T --it_max 8 --tol 1e-26 --floor_cut 10 >> $OUT/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $OUT/replan.out
