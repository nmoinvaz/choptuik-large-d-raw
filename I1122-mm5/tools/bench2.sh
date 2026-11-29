#!/bin/bash
# bench2.sh ROUNDS: second runtime pass at D 6666 only (#1122). The first pass (out_bench) had its round 2 of B at D 6666 run
# while another job of the D 20000 campaign (kstar_gain.py, about 1600% cpu, started 17:25 UTC) loaded the machine, so its
# pooled B / base ratio there (1.19) is confounded. Here the kernels alternate per CALL: base, A, B for qdr, then base, A, B
# for odr, in each round; each process is one kernel, one call, warm-up then 5 timed calls at 4 threads, nice 10.
# Load and the other jobs' state go to bench_load.log before each process. Stop rule: ROUNDS rounds, or 7200 s.
{
R=$HOME/Source/i1122
RAW=$HOME/Source/choptuik-large-d-raw
OUT=$R/out_bench2
mkdir -p $OUT
PY=$HOME/venv-314/bin/python
export HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
S6666=$RAW/I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz
T0=$(date +%s)
for r in $(seq 1 ${1:-3}); do
  for W in qdr odr; do
    for V in base A B; do
      [ $(( $(date +%s) - T0 )) -gt 7200 ] && { echo "$(date -u +%T) time cap 7200 s reached" >> $OUT/bench.log; echo done >> $OUT/bench.log; exit; }
      if [ $V = base ]; then SITE=$HOME/Source/fastmul7-site; else SITE=$R/site_$V; fi
      echo "$(date -u +%T) round $r $V D6666 $W load $(sysctl -n vm.loadavg) $(ps -axo pcpu,rss,command | grep -E 'form_s.py|kstar_gain.py' | grep -v grep | awk '{c+=$1; m+=$2} END{printf "campaign cpu%% %d rss_kB %d", c, m}')" >> $OUT/bench_load.log
      PYTHONPATH=$SITE nice -n 10 $PY $R/bench_s.py $OUT/bench_D6666.jsonl $S6666 --variant $V --threads 4 --reps 5 --what $W >> $OUT/bench_D6666.log 2>&1
      echo "$(date -u +%T) round $r $V $W exit $?" >> $OUT/bench.log
    done
  done
done
echo done >> $OUT/bench.log
exit
}
