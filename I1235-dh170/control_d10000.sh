#!/bin/bash
# #1235 judge control at D 10000: trueres (central 2^-140) on the stored iterates of #1222, R_seqt (6.69e-3 stored) and R_At (2.05e-35).
#   control_d10000.sh        needs i1231-lift inactive; output control/trueres.jsonl
R=/home/nathan/Source/choptuik-large-d-raw/I1235-dh170
Q=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
START=/home/nathan/scratch1222/start/release_ls_h13_D10000.0000.npz
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift is not inactive"; exit 7; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C $HP rev-parse HEAD)" = 63076f180141dbd4e2b45ec8f985309350017621 ] || { echo "HP is not 63076f18"; exit 3; }
[ -s $R/control/wall.txt ] && { echo "control already ran"; exit 4; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
T0=$(date -u +%s)
echo "control start $(date -u '+%F %T') UTC" >> $R/control/trueres.log
PYTHONPATH=$SITE nice -n 10 $PY -u form_s_nk.py trueres $START $R/control --kf 23 --kmax 23 --threads 8 --hexp 140 --central 1 \
  --items "Seqt=$Q/R_seqt/step_final.npz,At=$Q/R_At/step_final.npz" --commit 63076f18 >> $R/control/trueres.log 2>&1
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $R/control/wall.txt
exit $RC
