#!/bin/bash
# #1153 h22: the plan test again with a plan the kernel must notice (coarse gave new's max|F| to the last bit, so it showed nothing about the plan).
# drop:1 = new (harness control, bit for bit), drop:3, drop:8 = every 3rd / 8th point of the valley segment's plan. One thread each, nice 19, in parallel.
# systemd-run --user --unit=i1153h22r bash $H/run_h22_s3q_plandrop.sh
set -u
H=${H7:-$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22}
PY=$HOME/Source/venv-1153/bin/python3
P=$H/D3.0145p
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
for m in drop:1 drop:3 drop:8; do
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -I -u $HOME/Source/scratch1153/plan_test_b4.py $m $P/plan_${m/:/}.json --threads 1 > $P/plan_${m/:/}.out 2>&1 &
done
wait
echo "$(date -u '+%F %T') UTC plan test drop: $(cat $P/plan_drop1.out $P/plan_drop3.out $P/plan_drop8.out | tr '\n' ' ' | cut -c1-600)" >> $H/run.out
