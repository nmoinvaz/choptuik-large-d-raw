#!/bin/bash
# run_lift.sh D M START TAG [CAP_S]: one lift of #1231 on dh610 (10 threads, nice 10); rc in logs/<tag>.rc
set -u
R=$HOME/Source/choptuik-large-d-raw/I1231-dh610
D=$1; M=$2; START=$3; TAG=$4; CAP=${5:-10800}
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd $HOME/Source/choptuik-1153-nh/hp
timeout $CAP nice -n 10 $HOME/Source/venv-1153/bin/python -u highm_check.py lift --M=$M --start=$R/inputs/$START \
  --threads=10 --tag=$TAG --out=$R/out/lift_D${D}_M${M}.jsonl --no_dtau_timing --accept=1e-25 --floor_ratio=0.1 --jac=f64 \
  --kc=100 --ks=600 --nodes=${NODES:-0.000313,0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95} --renode_h=0.001 \
  >> $R/out/lift_D${D}_M${M}.log 2>&1
rc=$?
echo $rc > $R/logs/$TAG.rc
