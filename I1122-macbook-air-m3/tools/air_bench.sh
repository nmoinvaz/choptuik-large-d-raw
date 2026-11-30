#!/bin/bash
# air_bench.sh ROUNDS: alternating runtime bench on macbook-air-m3 (#1122): per round each kernel in turn runs D 1291
# (qdr, odr, qdc, ddc) and D 6666 (qdr, odr), 4 threads, warm-up then 5 timed calls. The kernel order rotates per round
# (base A B, A B base, B base A) so that a drift (thermal, background) does not always fall on one kernel. Before each
# process: wait until the CPU is at least 90% idle and the 1-min load is under 2 (cap 15 min, then run and log it).
# The load, idle, thermal limit, memory pressure and the three busiest processes go into bench_load.log.
{
R=$HOME/Source/i1122
RAW=$R/rawx
OUT=$R/out_bench
mkdir -p $OUT
PY=$R/venv/bin/python
export HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
S6666=$RAW/I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz
S1291=$RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
ORD=("base A B" "A B base" "B base A")
quiet() {  # wait for idle >= 90% and load < 2; cap 900 s
  local t0=$(date +%s) idle L
  while :; do
    L=$(sysctl -n vm.loadavg | awk '{print $2}')
    idle=$(top -l 2 -s 2 -n 0 | grep 'CPU usage' | tail -1 | sed -E 's/.* ([0-9.]+)% idle.*/\1/')
    if awk -v l=$L -v i=${idle:-0} 'BEGIN{exit !(l<2 && i>=90)}'; then return 0; fi
    [ $(( $(date +%s) - t0 )) -gt 900 ] && return 1
    sleep 10
  done
}
for r in $(seq 1 ${1:-3}); do
  O=${ORD[$(( (r-1) % 3 ))]}
  for V in $O; do
    for p in "D1291 $S1291 qdr,odr,qdc,ddc" "D6666 $S6666 qdr,odr"; do
      set -- $p
      quiet; Q=$?
      echo "$(date -u +%T) round $r $V $1 quiet_exit $Q load $(sysctl -n vm.loadavg) $(top -l 1 -n 0 | grep 'CPU usage') pressure $(sysctl -n kern.memorystatus_vm_pressure_level) $(pmset -g therm 2>&1 | grep -E 'CPU_Speed_Limit' | tr -d ' ') busiest: $(ps -axo pcpu,command | sort -nr | head -3 | awk '{printf "%s%% %s; ", $1, $2}' | cut -c1-200)" >> $OUT/bench_load.log
      PYTHONPATH=$R/site_$V nice -n 10 $PY $R/bench_s.py $OUT/bench_$1.jsonl $2 --variant $V --threads 4 --reps 5 --what $3 >> $OUT/bench_$1.log 2>&1
      echo "$(date -u +%T) round $r $V $1 exit $?" >> $OUT/bench.log
    done
  done
done
echo done >> $OUT/bench.log
exit
}
