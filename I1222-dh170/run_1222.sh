#!/bin/bash
# #1222: one release_ls run from D 10000's h13 state, on dh170 (8 threads, nice 10).
#   run_1222.sh NAME HARMS JOINT PC STEP_EST      e.g.  run_1222.sh A_joint 15,17,19,21,23 1 "" 7900
#                                                       run_1222.sh C_left15 15 1 auto 7600
# PC "" forms the preconditioner at the first step; "auto" loads the one beside the start state (h13's, kfreeze 13).
# The wall seconds of the python process go to NAME/wall.txt.
NAME=${1:?}; HARMS=${2:?}; JOINT=${3:?}; PC=$4; EST=${5:-}
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
START=/home/nathan/scratch1222/start/release_ls_h13_D10000.0000.npz
COMMIT=$(git -C $HP rev-parse --short=8 HEAD)
O=$R/$NAME; mkdir -p $O
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C ~/Source/choptuik-large-d-raw-push hash-object --no-filters $START)" = d129c179af0632dd98bdcb2a953b3ac55a70c4f0 ] || { echo "start blob differs"; exit 3; }
[ -s $O/wall.txt ] && { echo "$NAME already ran"; exit 4; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
T0=$(date -u +%s)
echo "$NAME start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, code $COMMIT, harms $HARMS joint $JOINT pc '$PC'" > $O/run.log
PYTHONPATH=$SITE nice -n 10 timeout ${TMO:-14000} $PY -u form_s.py release_ls $START $O --harm $HARMS --joint $JOINT --kmax 23 \
  --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc=$PC --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 ${EST:+--step_est $EST} --commit $COMMIT > $O/rls.log 2>&1
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $O/wall.txt
echo "$NAME end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, rc $RC" >> $O/run.log
