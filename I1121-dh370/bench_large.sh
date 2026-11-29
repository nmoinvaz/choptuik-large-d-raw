#!/bin/bash
cd /home/nathan/Source/i1121/md_bench
O=/home/nathan/Source/i1121/raw/I1121-dh370/bench/walk2_large.log
: > $O
echo "# dh370 $(date -u "+%F %T") load $(cut -d" " -f1-3 /proc/loadavg), walk2 2 reps, one thread, nice 5; full products n = 2 side - 1, MD_NTT_MIN_LG=13 (the PR); ntt = default, f64 = MUT_NO_NTT (the f64 tiles)" >> $O
WALK_SIDES=16384,32768,65536 nice -n 5 target/release/examples/walk2 2 2>&1 | grep --line-buffered -v "^  stats" >> $O
echo "# end $(date -u +%T) load $(cut -d" " -f1-3 /proc/loadavg)" >> $O
