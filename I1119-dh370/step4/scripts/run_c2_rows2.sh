#!/bin/bash
# #1119 step 4, cut 2 on dh370, second runner: the bit rows against step 3 (4 threads, one at a time; raw/STOP_c2 ends them before the
# next row), then the 8-part section of the check at ks 30 (at ks 120 one Jacobian took over an hour).
R=$HOME/Source/i1119
PY=$R/venv/bin/python
mkdir -p $R/raw/c2
echo "rows2 start $(date -u +%T)" >> $R/raw/c2/status.log
bash $R/c2/bits_c2.sh $R/c2/queue_c2.txt $R/raw/c2/bits >> $R/raw/c2/status.log 2>&1
[ -e $R/raw/STOP_c2 ] && { echo "rows2 stopped $(date -u +%T)" >> $R/raw/c2/status.log; exit 0; }
cd $R/hp_c2/hp || exit 2
PARTS=8 HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_c2:$R/site_md nice -n 10 $PY -X utf8 tangents_check.py $R/state/S13.npz 30 4 > $R/raw/c2/tangents_check_S13_ks30_t4_8parts.txt 2>&1
echo "tangents_check 8 parts exit $? $(date -u +%T)" >> $R/raw/c2/status.log
echo "rows done $(date -u +%T)" >> $R/raw/c2/status.log
