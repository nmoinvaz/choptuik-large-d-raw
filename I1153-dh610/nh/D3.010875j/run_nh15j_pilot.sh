#!/bin/bash
# #1153 D 3.010875 with --junk 8 (t5's hc 2026-12-13 03:04 UTC, option b): the same stop rules as nh/D3.010875/run_nh15_pilot.sh (it_max 8, gate 1e-3 after 3 calls,
# floor_cut 10, tol 1e-20, 6 h), from the fresh start. It waits until the junk chain has passed C (its log line "A start"), and does not start if the chain stopped.
# systemd-run --user --unit=i1153nh15j bash run_nh15j_pilot.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875j; J=$R/junk
PY=$HOME/Source/venv-1153/bin/python3
export PYTHONPATH=$HOME/Source/scratch1153/overlay
until grep -q 'A start' $J/run.out; do
  grep -q 'C missed its pass\|selftest failed' $J/run.out && { echo "$(date -u '+%F %T') UTC not started: junk C did not pass" >> $O/pilot.out; exit 1; }
  sleep 20
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, --junk 8, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $R/D3.010875/nh310875s_D3.010875_M320.npz $O --it_max 8 --tag nh310875j --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 --junk 8 >> $O/pilot.out 2>&1
echo "$(date -u '+%F %T') UTC pilot end rc $?" >> $O/pilot.out
