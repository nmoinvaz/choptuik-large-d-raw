#!/bin/bash
# #1235 judge control at D 10000 on dh610: trueres (central 2^-140) on #1222's stored iterates R_seqt (6.69e-3) and R_At (2.05e-35).
. /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/env_1235.sh
[ "$(git -C $HP rev-parse HEAD)" = $CODE ] || { echo "HP is not 63076f18"; exit 3; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C $HP/.. hash-object --no-filters $CSTATE | cut -c1-12)" = d129c179af06 ] || { echo "control start blob differs"; exit 3; }
[ -s $R/control/wall.txt ] && { echo "control already ran"; exit 4; }
cd $HP || exit 1
T0=$(date -u +%s)
echo "control start $(date -u '+%F %T') UTC" >> $R/control/trueres.log
nice -n 10 $PY -u form_s_nk.py trueres $CSTATE $R/control --kf 23 --kmax 23 --threads 8 --hexp 140 --central 1 \
  --items "Seqt=$Q/R_seqt/step_final.npz,At=$Q/R_At/step_final.npz" --commit 63076f18 >> $R/control/trueres.log 2>&1
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $R/control/wall.txt
exit $RC
