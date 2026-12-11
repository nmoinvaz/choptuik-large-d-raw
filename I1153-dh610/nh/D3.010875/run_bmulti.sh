#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec 17:30 UTC): the M 384 step split over blocks 6, 7, 21 and the rest, one f64 factorization, 8 threads, cap 3 h.
# Starts when fewer than two pilot jobs run (kf 346 ended or stopped at t5's 19:30 UTC cap): never as a third job. systemd-run --user --unit=i1153bmu bash $PWD/run_bmulti.sh
set -u
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875
PY=$HOME/Source/venv-1153/bin/python3
while [ "$(pgrep -fc "i1153/pilot.py")" -ge 4 ]; do sleep 20; done   # two pilots running = 4 matches (timeout wrapper and python each); a third job is not started
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC block_multi start" > $O/block_multi_m384.start
timeout 10800 nice -n 10 $PY -u $O/block_multi.py $O/nh310875_it2_D3.010875_M384.npz $O/block_multi_m384 --blocks 6,7,21 --threads 8 \
  --post $O/nh310875m384_D3.010875_M384_ckpt.npz --lam 0.0078125 --max_dz 33.85150866914879 --ref $O/block_split_m384_dz.npz --ref_block 21 \
  > $O/block_multi_m384.out 2>&1
rc=$?
echo $rc > $O/block_multi_m384.rc
