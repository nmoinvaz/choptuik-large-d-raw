#!/bin/bash
# #1153 cont384j D 3.0150, restart (t5's hc 05:05 UTC 14 Dec 2026, rule 2b): the first pilot (--junk 8) ended at call 3 (stop_lam, |F| 1.06e-3, the
# largest |F| in block 0, not the horizon block: h22/fblocks/ckpt3_D3.0150.out). Restart from its checkpoint (copy ckpt3_D3.0150_M384.npz) with
# --junk 16, --junk_delta_max 1e-9 (the default) and the walk's other flags, 10 threads, alone, 36000 s cap, a new tag cj30150w16.
# Pass: walk_check2.py (converged, <= 6 calls of this run, |F| < 1e-12, Delta within 1e-6 of the 21-node M 320 row). A push.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
S=$LIVE/I1153-dh610/nh
O=$S/cont384j
P=$O/D3.0150
PY=$HOME/Source/venv-1153/bin/python3
TABLE=$O/delta_tilted_lowD_b4118a19.csv
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
CK=$P/ckpt3_D3.0150_M384.npz
[ -f $CK ] || { log "restart 3.0150: no $CK"; exit 3; }
log "D 3.0150 restart pilot start from ${CK##*/} (sha256 $(sha256sum $CK | cut -c1-16)), --junk 16, timeout 36000 s, worktree rev $(git rev-parse --short=8 HEAD)"
RJ=($P/cj30150w16_D*_M384.json)
if [ ! -e "${RJ[0]}" ]; then
  PYTHONPATH=$HOME/Source/scratch1153/overlay timeout 36000 nice -n 10 $PY -u i1153/pilot.py $CK $P --tag cj30150w16 --threads 10 \
    --start_max 1e-2 --tol 1e-12 --floor_cut 10 --junk 16 --it_max 6 >> $O/logs/3.0150w16.out 2>&1
  log "D 3.0150 restart pilot end rc $?"
  RJ=($P/cj30150w16_D*_M384.json)
fi
[ -e "${RJ[0]}" ] || { log "point 3.0150 restart MISS: no result json"; exit 7; }
$PY -I $O/walk_check2.py ${RJ[0]} 3.0150 $TABLE 1e-6 >> $O/run.out 2>&1 || { log "point 3.0150 restart MISS: the check failed"; exit 7; }
log "point 3.0150 restart PASS"
bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/cont384j "I1153-dh610: cont384j D 3.0150 restart, --junk 16" >> $O/run.out 2>&1 || log "push failed"
