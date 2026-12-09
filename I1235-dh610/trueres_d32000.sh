#!/bin/bash
# #1235: trueres on D 32000's step_final (forward 2^-210 and central 2^-130 beside the judge's 2^-140) and at a 1.001 scale (the judge's control at this D).
#   trueres_d32000.sh EST_S
. /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/env_1235.sh
EST=${1:?}; CAP=50400; O=$R/D32000
[ $(( $(date -u +%s) + EST )) -le $(( $(cat $O/cap_start.txt) + CAP )) ] || { echo "past the cap"; exit 6; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
cd $HP || exit 1
echo "trueres start $(date -u '+%F %T') UTC" >> $O/trueres.log
nice -n 10 $PY -u form_s_nk.py trueres $STATE $O --kf 23 --kmax 23 --threads 8 --hexp 140 --central 1 \
  --items "At=$O/step_final.npz,Atctl=$O/step_final.npz@1.001" --also f210,c130 --commit 63076f18 >> $O/trueres.log 2>&1 &
PID=$!
memwatch $O $PID &
wait $PID
RC=$?
echo "trueres end $(date -u '+%F %T') UTC rc $RC" >> $O/trueres.log
exit $RC
