#!/bin/bash
# #1153: D 3.0150 at M 320 (t5's order of 10 Dec 06:33 UTC): replan of the 3.0155 state, sign and zero control builds, the build
# from the quad predictor over 3.0155, 3.016, 3.017, then pilot.py with --it_max 8 --tol 1e-20 and its own floor rule (floor_cut 10,
# accept 1e-20: a call that cuts |F| by less than 10x while |F| >= 1e-20 stops the run, the checkpoint holds the state after that
# call). Run as: systemd-run --user --unit=i1153m3150 -p MemoryAccounting=yes bash run_m3150.sh
# Hard stop 12:30 UTC. Threads 10 while an i1235* unit is active, else 18.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610/m317
O=$R/D3.015q
Z1D=$R/D3.0155; Z2=$R/D3.016/m317r_D3.0160_M320.npz; Z3=$R/D3.017/m317r_D3.0170_M320.npz
TAG=m3150q
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $O
left=$(( $(date -u -d '2026-12-10 12:30' +%s) - $(date -u +%s) ))
if [ "$(systemctl --user list-units 'i1235*' --state=active --no-legend | wc -l)" -gt 0 ]; then T=10; else T=18; fi
echo "3.015 $T" > $O/threads_now.txt
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "D 3.015 start, rev $(git rev-parse --short=8 HEAD), threads $T, cap left $left s"
Z1=$Z1D/m317r_D3.0155_M320.npz
if [ ! -e $Z1 ]; then
  nice -n 10 $PY -u i1153/pilot.py $Z1D/m317_D3.0155_M320.npz $Z1D --replan --tag m317r --threads $T --tol 1e-20 >> $O/replan.out 2>&1
  log "replan of 3.0155 rc $?"
fi
[ -e $Z1 ] || { log "no replanned 3.0155 state"; exit 4; }
for mu in sign zero; do
  [ -e $O/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.015 --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --refs $LIVE-push > $O/${TAG}_${mu}_build.out 2>&1
  log "control $mu rc $? (must be 1)"
done
if [ ! -e $O/${TAG}s_D3.0150_M320.npz ]; then
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z1 $Z2 $Z3 3.015 --tag $TAG --threads $T --delta0 quad --refs $LIVE-push \
    > $O/${TAG}_build.out 2>&1
  rc=$?
  log "build rc $rc"
  [ $rc = 0 ] || exit 5
fi
left=$(( $(date -u -d '2026-12-10 12:30' +%s) - $(date -u +%s) ))
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/${TAG}s_D3.0150_M320.npz $O --it_max 8 --tag $TAG --threads $T \
  --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 >> $O/run.out 2>&1
rc=$?
log "pilot rc $rc"
echo $rc > $O/run.rc
