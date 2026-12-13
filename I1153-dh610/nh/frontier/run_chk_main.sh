#!/bin/bash
# t5's hc of 05:36 UTC 13 Dec: plan-only acceptance of the main kernel (venv-main, worktree b9064340b) on seed nh3110r, 4 threads.
# Must print "2531 -> 4584" and a state 0 |F| of 6.40e-07, as the venv-1153 kernel did.
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
O=$R/frontier/chk_main
cd $HOME/Source/choptuik-main/hp || exit 1
echo "$(date -u '+%F %T') UTC start, rev $(git rev-parse --short=9 HEAD), kernel $($HOME/Source/venv-main/bin/python3 -c 'import hpkernel;print(hpkernel.__file__)')" >> $O/run.out
timeout 3600 nice -n 10 /usr/bin/time -v $HOME/Source/venv-main/bin/python3 -u i1153/pilot.py $R/D3.0110/nh3110r_D3.0110_M320.npz $O \
  --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 0 --tag chk_main --threads 4 --no_resume > $O/pilot.out 2> $O/time.out
echo "$(date -u '+%F %T') UTC end rc $?" >> $O/run.out
