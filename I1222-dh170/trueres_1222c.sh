#!/bin/bash
# #1222 Amendment 3: form_s_nk.py trueres at D 10000 (kfreeze 23, the release's kmax 23), records to $R/trueres.jsonl.
#   trueres_1222c.sh EST_S ITEMS [ALSO]      items as `NAME=spec,...` (step_spec; paths relative to $R)
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
START=/home/nathan/scratch1222/start/release_ls_h13_D10000.0000.npz
EST=${1:?}; ITEMS=${2:?}; ALSO=$3
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift is not inactive"; exit 7; }
[ -s $R/cap_start.txt ] && [ $(( $(date -u +%s) + EST )) -le $(( $(cat $R/cap_start.txt) + 18000 )) ] || { echo "past the 5 h cap (or no cap_start.txt)"; exit 6; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
IT=$(echo "$ITEMS" | sed -E "s#=([^,~@]*)#=$R/\1#g; s#~([^,@]*)#~$R/\1#g")
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
echo "trueres start $(date -u '+%Y-%m-%d %H:%M:%S') UTC items $IT also $ALSO" >> $R/trueres.log
PYTHONPATH=$SITE nice -n 10 $PY -u form_s_nk.py trueres $START $R --kf 23 --kmax 23 --threads 8 --hexp 140 --central 1 \
  --items "$IT" ${ALSO:+--also $ALSO} --commit $(git -C $HP rev-parse --short=8 HEAD) >> $R/trueres.log 2>&1
RC=$?
echo "trueres end $(date -u '+%Y-%m-%d %H:%M:%S') UTC rc $RC" >> $R/trueres.log
exit $RC
