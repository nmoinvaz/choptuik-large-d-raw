#!/bin/bash
# far_time.sh ROUNDS CALLS WHAT [ORDERS]: alternating runtime bench on dh370 (#1122, t5's far-point order): per round each kernel
# in turn (AJ then GJ, GJ then AJ, ...) runs bench_far.py at D 1291 (the state of the bit checks): CALLS calls per operation,
# the first the warm-up. 4 threads, nice 10, one process per kernel and round. Output raw/I1122-dh370/far/.
{
R=$HOME/Source/i1122
OUT=$R/raw/I1122-dh370/far
mkdir -p $OUT
PY=$R/venv/bin/python
S1291=$R/raw/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
ORD=("AJ GJ" "GJ AJ" "AJ GJ")
for r in $(seq 1 ${1:-3}); do
  O=${ORD[$(( (r-1) % 3 ))]}
  for V in $O; do
    echo "$(date -u +%T) round $r $V start load $(cut -d' ' -f1-3 /proc/loadavg) busiest: $(ps -eo pcpu,args --sort=-pcpu | sed -n 2,4p | awk '{printf "%s%% %s; ", $1, $2}' | cut -c1-200)" >> $OUT/far_load.log
    cd $R/hp_$V/hp
    HP_DIR=$R/hp_$V/hp PYTHONPATH=$R/site_$V nice -n 10 $PY $R/bench_far.py $OUT/far_$V.jsonl $S1291 --variant $V --threads 4 --calls ${2:-2} --what ${3:-qdr,odr,qdv,odv} >> $OUT/far_${V}_r$r.log 2>&1
    echo "$(date -u +%T) round $r $V exit $?" >> $OUT/far.log
  done
done
echo done >> $OUT/far.log
exit
}
