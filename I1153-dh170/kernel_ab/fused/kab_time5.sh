#!/bin/bash
# Y F Z Y F Z beside job 2, --threads 4 --reps 6, then perf stat of F at 4 threads
K=~/Source/choptuik-large-d-raw/I1153-dh170/kernel_ab/fused
P=~/Source/i1274-scratch/perf
n=0
for b in Y F Z Y F Z; do
  n=$((n+1))
  w=choptuik-kab-${b,,}; v=venv-kab-${b,,}
  cd ~/Source/$w/hp
  echo "$(date -u +%R) run $n build $b load $(cut -d' ' -f1-3 /proc/loadavg)"
  ~/Source/$v/bin/python step_timing_check.py --driver=installed --threads 4 --reps 6 > $K/time_${n}_$b.log 2>&1
  rc=$?
  echo "$(date -u +%R) run $n build $b exit $rc"
done
cd ~/Source/choptuik-kab-f/hp
echo "$(date -u +%R) F t4 stat start load $(cut -d' ' -f1-3 /proc/loadavg)"
perf stat -e cycles,instructions,cache-references,cache-misses,LLC-loads,LLC-load-misses -o $K/F_t4.stat -- ~/Source/venv-kab-f/bin/python step_timing_check.py --driver=installed --threads=4 --reps=3 > $K/F_t4_run.log 2>&1
echo "$(date -u +%R) F t4 perf exit $?"
