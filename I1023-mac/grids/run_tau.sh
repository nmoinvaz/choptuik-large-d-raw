#!/bin/bash
# The truncation scale tau_N of #1023's three-grid test (from the raw checkout's root), after lane A:
#   bash I1023-mac/grids/run_tau.sh WORKTREE
WT="$1"; G=I1023-mac/grids
PY="nice -n 10 /Users/nathan/venv-314/bin/python"
wait-arriba log --pattern "lane A done" --timeout 60m $G/logs/lanes.log
for N in 101 121 141; do
  S=$G/states/U0_$N.npz
  [ $N = 121 ] && S=I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz
  $PY $WT/solver/rt/rt_resample_res.py $S $N,201 > $G/logs/tau_$N.log 2>&1
  echo $? > $G/logs/tau_$N.exit
done
$PY $WT/solver/rt/rt_held_map.py --selftest > $G/logs/map_selftest.log 2>&1; echo $? > $G/logs/map_selftest.exit
$PY $WT/solver/rt/rt_held_map.py --selftest --mutate=transpose > $G/logs/map_selftest_transpose.log 2>&1
echo $? > $G/logs/map_selftest_transpose.exit
date -u '+%Y-%m-%d %H:%M:%S tau done' >> $G/logs/lanes.log
