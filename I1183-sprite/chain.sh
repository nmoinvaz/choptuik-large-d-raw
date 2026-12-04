#!/bin/bash
# chain.sh TREE K: the stages of planted_kK.py in the order of its docstring, in TREE (a fresh export of main), under nice -n 10
TREE=$1; K=$2
PY=/home/sprite/venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $TREE/solver/inner_amp || exit 9
mkdir -p $TREE/stage_out
for st in converge plants real ring calib recomplete project combine table; do
  t0=$(date +%s)
  nice -n 10 $PY -I planted_k$K.py $st --scratch $TREE/scratch_k${K}_$st > $TREE/stage_out/planted_k${K}_$st.out 2> $TREE/stage_out/planted_k${K}_$st.err
  rc=$?
  echo "planted_k${K} $st exit $rc time $(( $(date +%s) - t0 )) s" >> $TREE/stage_out/chain_k$K.log
done
