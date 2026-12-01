#!/bin/bash
# #1098 D 10000 on dh170 (coordinator, 2026-12-01): the k* stage again, with kstar_stage.sh v3 (raw c62008491, blob
# 47302d60), which matches the states by name; v2 took release_ls_h23_D10000.0000_pc.npz as the final state and stopped
# with rc 3 at 12:24:37 UTC (its folder kept as kstar_v2fail). Settings as d10000_a_170.sh's last lines.
{
O=/home/nathan/Source/choptuik-large-d-raw-1088a-live/I1098-dh170/ladder/D10000/tail_a; T=$O/tools; TH=8
HP=/home/nathan/Source/choptuik-nk/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python; COMMIT=16166226
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
[ "$(git -C $LV hash-object --no-filters $T/kstar_stage.sh)" = 47302d6053d5d999ceaf90ca15fdfe5d13981bc1 ] || { log "kstar rerun: tools/kstar_stage.sh is not v3"; exit 3; }
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
log "kstar rerun with kstar_stage.sh v3 (raw c62008491)"
bash $T/hold_timeouts.sh $O 144000 $O/hold_timeouts.log &
HP=$HP SITE=$SITE PY=$PY EXTRA= INNER_CHORD=0 COMMIT=$COMMIT bash $T/kstar_stage.sh $O $O/kstar $TH
r=$?
log "kstar rc $r"
echo "job rc $r $(date -u +%H:%M:%S)" >> $O/run.log
exit $r
}
