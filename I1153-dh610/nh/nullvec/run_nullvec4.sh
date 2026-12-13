#!/bin/bash
# #1153 nullvec step 10 on dh610 (t5's hc 2026-12-13 02:17 UTC): K 21 state of D 3.022, beside the junk chain at nice 10. Log: run4.out, RSS: rss4.log
# (the sampler only logs).  systemd-run --user --unit=i1153nv4 bash run_nullvec4.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610
O=$R/nh/nullvec
source $HOME/Source/venv-1153/bin/activate
export OPENBLAS_NUM_THREADS=10
cd $HOME/Source/choptuik-nullvec/hp || exit 1
echo "$(date -u '+%F %T') UTC nv_D3.0220_M384 start (rev $(git rev-parse --short=8 HEAD))" >> $O/run4.out
( while true; do echo "$(date -u '+%F %T') $(ps -eo rss,args | awk '$2 ~ /python3$/ && /i1153\/(nullvec|pilot).py/ {printf "%s %.2f GB; ", (/nullvec/ ? "nv" : "pilot"), $1/1048576}') $(free -m | awk '/Mem/ {printf "avail %.1f GB", $7/1024}')" >> $O/rss4.log; sleep 60; done ) &
SAMP=$!
nice -n 10 python3 -u i1153/nullvec.py $R/nh/cont384/states/nh_D3.0220_M384.npz $O/nv_D3.0220_M384.json --its 6 --threads 10 > $O/nv_D3.0220_M384.out 2>&1
rc=$?
kill $SAMP
echo "$(date -u '+%F %T') UTC nv_D3.0220_M384 end rc $rc" >> $O/run4.out
