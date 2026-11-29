#!/bin/bash
# bench3.sh ROUNDS: third runtime pass (#1122), D 1291 only, the column-Jacobian calls (qdc, ddc) and the residuals, per CALL
# alternation like bench2.sh. Pass 1 gave B / base 1.047 and 1.058 per round on qdc (pooled 1.033), under the 1.05 bar only
# by the pooling. Starts when bench2.sh ends. Stop rule: ROUNDS rounds, or 7200 s.
{
R=$HOME/Source/i1122
RAW=$HOME/Source/choptuik-large-d-raw
OUT=$R/out_bench3
mkdir -p $OUT
while pgrep -f "bench2.sh" > /dev/null; do sleep 30; done
PY=$HOME/venv-314/bin/python
export HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
S1291=$RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
T0=$(date +%s)
for r in $(seq 1 ${1:-3}); do
  for W in qdc ddc qdr odr; do
    for V in base A B; do
      [ $(( $(date +%s) - T0 )) -gt 7200 ] && { echo "$(date -u +%T) time cap 7200 s reached" >> $OUT/bench.log; echo done >> $OUT/bench.log; exit; }
      if [ $V = base ]; then SITE=$HOME/Source/fastmul7-site; else SITE=$R/site_$V; fi
      echo "$(date -u +%T) round $r $V D1291 $W load $(sysctl -n vm.loadavg) $(ps -axo pcpu,rss,command | grep -E 'form_s.py|kstar_gain.py' | grep -v grep | awk '{c+=$1; m+=$2} END{printf "campaign cpu%% %d rss_kB %d", c, m}')" >> $OUT/bench_load.log
      PYTHONPATH=$SITE nice -n 10 $PY $R/bench_s.py $OUT/bench_D1291.jsonl $S1291 --variant $V --threads 4 --reps 5 --what $W >> $OUT/bench_D1291.log 2>&1
      echo "$(date -u +%T) round $r $V $W exit $?" >> $OUT/bench.log
    done
  done
done
echo done >> $OUT/bench.log
exit
}
