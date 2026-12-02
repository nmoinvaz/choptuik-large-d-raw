#!/bin/bash
# #1098 D 10000 on dh170 (coordinator, 2026-12-02): the k* stage once more, with kstar_stage.sh v4 (raw c9d7de3ca, blob
# c524e441): it reuses kstar/gain.log (gain_qd from the 19:36 run) and re-converges under a 200 h cap. v3's 3 h timeout
# ended the re-converge at 00:30 (hold_timeouts.sh had quit on run.log's earlier "job rc" line); its partial rls.log is
# kept as kstar/rls_timeout3h.log. Settings as d10000_a_170.sh's last lines.
{
O=/home/nathan/Source/choptuik-large-d-raw-1088a-live/I1098-dh170/ladder/D10000/tail_a; T=$O/tools; TH=8
HP=/home/nathan/Source/choptuik-nk/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python; COMMIT=16166226
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
[ "$(git -C $LV hash-object --no-filters $T/kstar_stage.sh)" = c524e441c6ea8deeb0416e12bcdd737e62363a85 ] || { log "kstar rerun 2: tools/kstar_stage.sh is not v4"; exit 3; }
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
log "kstar rerun 2 with kstar_stage.sh v4 (raw c9d7de3ca), gain reused, re-converge cap 200 h"
HP=$HP SITE=$SITE PY=$PY EXTRA= INNER_CHORD=0 COMMIT=$COMMIT KSTAR_CAP=200h bash $T/kstar_stage.sh $O $O/kstar $TH
r=$?
log "kstar rc $r"
echo "job rc $r $(date -u +%H:%M:%S)" >> $O/run.log
exit $r
}
