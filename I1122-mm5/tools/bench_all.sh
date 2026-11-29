#!/bin/bash
# bench_all.sh ROUNDS: alternating kernels base, A, B, base, ... (#1122); each process is one kernel at one state:
# warm-up then 5 timed calls at 4 threads, nice 10, the same HP_* settings as hash_all.sh. The load and the D 20000 job's
# state (form_s.py cpu % and rss) go to bench_load.log before each process. D 6666: the residuals only (its column
# Jacobian takes 200 s a call under this load); D 1291: the residuals and the column Jacobian tasks.
{
R=$HOME/Source/i1122
RAW=$HOME/Source/choptuik-large-d-raw
OUT=$R/out_bench
mkdir -p $OUT
while pgrep -f "octo_all.sh|octo_hashes.py|jet_by_order_check.py|hash_s.py" > /dev/null; do sleep 30; done  # no job of mine beside the bench
PY=$HOME/venv-314/bin/python
export HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
S6666=$RAW/I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz
S1291=$RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
for r in $(seq 1 ${1:-3}); do
  for V in base A B; do
    if [ $V = base ]; then SITE=$HOME/Source/fastmul7-site; else SITE=$R/site_$V; fi
    for p in "D1291 $S1291 qdr,odr,qdc,ddc" "D6666 $S6666 qdr,odr"; do
      set -- $p
      echo "$(date -u +%T) round $r $V $1 load $(sysctl -n vm.loadavg) $(ps -axo pcpu,rss,command | grep form_s.py | grep -v grep | awk '{c+=$1; m+=$2} END{printf "form_s cpu%% %d rss_kB %d", c, m}')" >> $OUT/bench_load.log
      PYTHONPATH=$SITE nice -n 10 $PY $R/bench_s.py $OUT/bench_$1.jsonl $2 --variant $V --threads 4 --reps 5 --what $3 >> $OUT/bench_$1.log 2>&1
      echo "$(date -u +%T) round $r $V $1 exit $?" >> $OUT/bench.log
    done
  done
done
echo done >> $OUT/bench.log
exit
}
