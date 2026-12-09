#!/bin/bash
# #1235 at D 32000 on dh610: joint release h15-h23 at kfreeze 23 from the post-h15-step state, a new pc, the GCR stopped on the true residual
# (central 2^-140 judge), 8 threads, nice 10. The step is logged and not taken. The memory watch only alerts.
#   run_d32000.sh EST TMO     e.g. run_d32000.sh 36000 50000
# Refuses unless control/check.txt ends PASS (exit 8) and the 14 h cap, counted from D32000/cap_start.txt, allows it (exit 6).
. /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/env_1235.sh
EST=${1:?}; TMO=${2:?}; CAP=50400
O=$R/D32000; mkdir -p $O
tail -1 $R/control/check.txt | grep -q PASS || { echo "the control has not passed"; exit 8; }
[ -s $O/cap_start.txt ] || date -u +%s > $O/cap_start.txt
[ $(( $(date -u +%s) + EST )) -le $(( $(cat $O/cap_start.txt) + CAP )) ] || { echo "past the cap"; exit 6; }
[ "$(git -C $HP rev-parse HEAD)" = $CODE ] || { echo "HP is not 63076f18"; exit 3; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C $HP/.. hash-object --no-filters $STATE | cut -c1-8)" = cb2ee794 ] || { echo "start blob differs from cb2ee794"; exit 3; }
[ -s $O/wall.txt ] && { echo "D 32000 already ran"; exit 4; }
cd $HP || exit 1
T0=$(date -u +%s)
echo "D 32000 start $(date -u '+%F %T') UTC, code $(git rev-parse --short=8 HEAD), state $STATE, est $EST, tmo $TMO" > $O/run.log
nice -n 10 timeout $TMO $PY -u form_s.py release_ls $STATE $O --harm 15,17,19,21,23 --joint 1 --kmax 23 \
  --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc= --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 --step_est $EST --nk_long 1 --nk_central 0 --nk_step_tol 1e-12 \
  --nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3 --commit 63076f18 > $O/rls.log 2>&1 &
PID=$!
memwatch $O $PID &
wait $PID
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $O/wall.txt
echo "D 32000 end $(date -u '+%F %T') UTC, rc $RC" >> $O/run.log
exit $RC
