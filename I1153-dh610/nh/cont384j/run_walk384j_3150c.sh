#!/bin/bash
# #1153 cont384j D 3.0150, restart from the build's start state (t5's hc 05:21 UTC 14 Dec 2026): the first pilot (--junk 8, tag cj30150) ended at
# call 3 (stop_lam, |F| 1.06e-3, largest in block 0, not the horizon block: h22/fblocks/ckpt3_D3.0150.out). This run changes one flag, --junk 16
# (--junk_delta_max 1e-9 as before), from the same start state c30150qs (the cubic predictor, F 2.3e-3), 10 threads, alone, 36000 s cap, a new tag
# cj30150v16 (a different tag, so the old checkpoint is not read). The earlier restart from the call-3 checkpoint (unit i1153w16, tag cj30150w16)
# was stopped after 1 min at t5's order.
# Pass: walk_check2.py (converged, <= 6 calls, |F| < 1e-12, Delta within 1e-6 of the 21-node M 320 row). A push.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
O=$S/cont384j
P=$O/D3.0150
PY=$HOME/Source/venv-1153/bin/python3
TABLE=$O/delta_tilted_lowD_b4118a19.csv
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
START=($P/c30150qs_D*_M384.npz)
[ -e "${START[0]}" ] || { log "restart 3.0150: no start state"; exit 3; }
log "D 3.0150 restart pilot start from ${START[0]##*/} (sha256 $(sha256sum ${START[0]} | cut -c1-16)), --junk 16, timeout 36000 s, worktree rev $(git rev-parse --short=8 HEAD)"
RJ=($P/cj30150v16_D*_M384.json)
if [ ! -e "${RJ[0]}" ]; then
  PYTHONPATH=$HOME/Source/scratch1153/overlay timeout 36000 nice -n 10 $PY -u i1153/pilot.py ${START[0]} $P --tag cj30150v16 --threads 10 \
    --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk 16 --it_max 6 >> $O/logs/3.0150v16.out 2>&1
  log "D 3.0150 restart pilot end rc $?"
  RJ=($P/cj30150v16_D*_M384.json)
fi
[ -e "${RJ[0]}" ] || { log "point 3.0150 restart MISS: no result json"; exit 7; }
$PY -I $O/walk_check2.py ${RJ[0]} 3.0150 $TABLE 1e-6 >> $O/run.out 2>&1 || { log "point 3.0150 restart MISS: the check failed"; exit 7; }
log "point 3.0150 restart PASS"
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/cont384j "I1153-dh610: cont384j D 3.0150 restart, --junk 16" >> $O/run.out 2>&1 || log "push failed"
