#!/bin/bash
# #1235: trueres on a far run's step_final (forward 2^-210 and central 2^-130 beside the judge's 2^-140) and at a 1.001 scale (the
# judge's control at this D), as in #1222's segment 1.   trueres_far.sh D EST_S
D=${1:?}; EST=${2:?}; XTRA=$3
R=/home/nathan/Source/choptuik-large-d-raw/I1235-dh170
case $D in 20000) CAP=28800; SRC=I1098-mm5/ladder/D20000/tail_nk;; 32000) CAP=50400; SRC=I1098-dh610/ladder/D32000/tail;; *) exit 1;; esac
STATE=/home/nathan/Source/choptuik-large-d-raw-push/$SRC/release_ls_h15_D$D.0000_step.npz
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
O=$R/D$D
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift is not inactive"; exit 7; }
[ $(( $(date -u +%s) + EST )) -le $(( $(cat $O/cap_start.txt) + CAP )) ] || { echo "past the cap"; exit 6; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
echo "trueres start $(date -u '+%F %T') UTC" >> $O/trueres.log
PYTHONPATH=$SITE nice -n 10 $PY -u form_s_nk.py trueres $STATE $O --kf 23 --kmax 23 --threads 8 --hexp 140 --central 1 \
  --items "At=$O/step_final.npz,Atctl=$O/step_final.npz@1.001${XTRA:+,$XTRA}" --also f210,c130 --commit 63076f18 >> $O/trueres.log 2>&1
RC=$?
echo "trueres end $(date -u '+%F %T') UTC rc $RC" >> $O/trueres.log
exit $RC
