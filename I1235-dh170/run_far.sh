#!/bin/bash
# #1235: the R-At recipe of #1222 at a far point: a joint release of h15-h23 from the post-h15-step state with a new pc at kfreeze 23
# and the GCR's stop on the true residual (--nk_true_tol 1e-30, the judge a central 2^-140 product), on dh170 (8 threads, nice 10).
# The step is logged and not taken. step_final.npz and step_j<k>.npz go to D<D>/; mem.log gets the RSS and the cgroup memory per minute.
#   run_far.sh D STATE_BLOB8 EST TMO      e.g. run_far.sh 20000 0936f744 20500 25200
# Needs i1231-lift inactive (exit 7) and control/check.txt ending PASS (exit 8); refuses at the 8 h (D 20000) or 14 h (D 32000) cap
# counted from D<D>/cap_start.txt written by the first start (exit 6).
D=${1:?}; SHA=${2:?}; EST=${3:?}; TMO=${4:?}
R=/home/nathan/Source/choptuik-large-d-raw/I1235-dh170
case $D in 20000) CAP=28800; SRC=I1098-mm5/ladder/D20000/tail_nk;; 32000) CAP=50400; SRC=I1098-dh610/ladder/D32000/tail;; *) echo "D?"; exit 1;; esac
STATE=/home/nathan/Source/choptuik-large-d-raw-push/$SRC/release_ls_h15_D$D.0000_step.npz
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
O=$R/D$D; mkdir -p $O
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift is not inactive"; exit 7; }
tail -1 $R/control/check.txt | grep -q PASS || { echo "the control has not passed"; exit 8; }
[ -s $O/cap_start.txt ] || date -u +%s > $O/cap_start.txt
[ $(( $(date -u +%s) + EST )) -le $(( $(cat $O/cap_start.txt) + CAP )) ] || { echo "past the cap"; exit 6; }
[ "$(git -C $HP rev-parse HEAD)" = 63076f180141dbd4e2b45ec8f985309350017621 ] || { echo "HP is not 63076f18"; exit 3; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C ~/Source/choptuik-large-d-raw-push hash-object --no-filters $STATE | cut -c1-8)" = "$SHA" ] || { echo "start blob differs from $SHA"; exit 3; }
[ -s $O/wall.txt ] && { echo "D $D already ran"; exit 4; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
T0=$(date -u +%s)
echo "D $D start $(date -u '+%F %T') UTC, code $(git rev-parse --short=8 HEAD), state $STATE, est $EST, tmo $TMO" > $O/run.log
PYTHONPATH=$SITE nice -n 10 timeout $TMO $PY -u form_s.py release_ls $STATE $O --harm 15,17,19,21,23 --joint 1 --kmax 23 \
  --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc= --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 --step_est $EST --nk_long 1 --nk_central 0 --nk_step_tol 1e-12 \
  --nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3 --commit 63076f18 > $O/rls.log 2>&1 &
PID=$!
CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
( while kill -0 $PID 2>/dev/null; do
    echo "$(date -u '+%F %T') rss_kb $(ps -o rss= -p $PID --ppid $PID 2>/dev/null | awk '{s+=$1} END{print s}') cg_cur_kb $(( $(cat $CG/memory.current) / 1024 )) cg_peak_kb $(( $(cat $CG/memory.peak 2>/dev/null || echo 0) / 1024 ))" >> $O/mem.log
    sleep 60
  done ) &
wait $PID
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $O/wall.txt
echo "D $D end $(date -u '+%F %T') UTC, rc $RC" >> $O/run.log
exit $RC
