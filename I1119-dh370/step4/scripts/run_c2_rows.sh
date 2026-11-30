#!/bin/bash
# #1119 step 4, cut 2 on dh370: the Jacobian-with-tangents check, then the bit rows against step 3's hashes.
R=$HOME/Source/i1119
PY=$R/venv/bin/python
cd $R/hp_c2/hp || exit 2
HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_c2:$R/site_md nice -n 10 $PY -X utf8 tangents_check.py $R/state/S13.npz 120 4 > $R/raw/c2/tangents_check_S13_ks120_t4.txt 2>&1
echo "tangents_check exit $? $(date -u +%T)" >> $R/raw/c2/status.log
bash $R/c2/bits_c2.sh $R/c2/queue_c2.txt $R/raw/c2/bits >> $R/raw/c2/status.log 2>&1
echo "rows done $(date -u +%T)" >> $R/raw/c2/status.log
