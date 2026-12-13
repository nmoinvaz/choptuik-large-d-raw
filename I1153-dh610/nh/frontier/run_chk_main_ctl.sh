#!/bin/bash
# control of run_chk_main.sh: --replan alone (no --replan_all), as the old kernel's D3.0110f/check/ctl. Expected |F| 8.76e-28 at state 0.
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
O=$R/frontier/chk_main_ctl
cd $HOME/Source/choptuik-main/hp || exit 1
echo "$(date -u '+%F %T') UTC start, rev $(git rev-parse --short=9 HEAD)" >> $O/run.out
timeout 3600 nice -n 10 $HOME/Source/venv-main/bin/python3 -u i1153/pilot.py $R/D3.0110/nh3110r_D3.0110_M320.npz $O \
  --replan --tol_step 1e-32 --hmax 0.05 --it_max 0 --tag chk_main_ctl --threads 4 --no_resume > $O/pilot.out 2>&1
echo "$(date -u '+%F %T') UTC end rc $?" >> $O/run.out
