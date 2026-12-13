#!/bin/bash
# #1153 nullvec step 9 on dh610 (t5's hc 2026-12-12 23:53 UTC, option B): waits for unit i1153nv2, then one run. Log: run3.out
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610
O=$R/nh/nullvec
while systemctl --user is-active -q i1153nv2; do sleep 20; done
grep -q found $O/plant2_D3.0180_M320.out || { echo "$(date -u '+%F %T') UTC step 9 not run: the step-6 control did not print found" >> $O/run3.out; exit 1; }
source $HOME/Source/venv-1153/bin/activate
export OPENBLAS_NUM_THREADS=10
cd $HOME/Source/choptuik-nullvec/hp || exit 1
echo "$(date -u '+%F %T') UTC nv_D3.0260_M384 start (rev $(git rev-parse --short=8 HEAD))" >> $O/run3.out
nice -n 10 python3 -u i1153/nullvec.py $R/rn384/rn384_D3.0260_M384.npz $O/nv_D3.0260_M384.json --its 6 --threads 10 > $O/nv_D3.0260_M384.out 2>&1
echo "$(date -u '+%F %T') UTC nv_D3.0260_M384 end rc $?" >> $O/run3.out
