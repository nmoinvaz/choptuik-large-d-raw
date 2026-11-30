#!/bin/bash
# #1119 step 4, cut 2 on dh370: the 8-part section of tangents_check at ks 30, run by hand after the bit rows (the second runner
# stopped before it because raw/STOP_c2 was set to keep it off the machine while t58 timed jobs).
R=$HOME/Source/i1119
PY=$R/venv/bin/python
echo "check8 start $(date -u +%T)" >> $R/raw/c2/status.log
cd $R/hp_c2/hp || exit 2
PARTS=8 HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_c2:$R/site_md nice -n 10 $PY -X utf8 tangents_check.py $R/state/S13.npz 30 4 > $R/raw/c2/tangents_check_S13_ks30_t4_8parts.txt 2>&1
echo "tangents_check 8 parts exit $? $(date -u +%T)" >> $R/raw/c2/status.log
echo "check8 done $(date -u +%T)" >> $R/raw/c2/status.log
