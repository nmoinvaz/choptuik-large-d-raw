#!/bin/bash
# chain_nodes.sh TREE: the stages of planted_k19.py under --nodes scan41J1250 (the mode the stored K 19 files were written in), in docstring order
TREE=$1
PY=/home/sprite/venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $TREE/solver/inner_amp || exit 9
mkdir -p $TREE/stage_out
for st in converge plants real ring calib recomplete project combine table; do
  t0=$(date +%s)
  nice -n 10 $PY -I planted_k19.py $st --nodes scan41J1250 --scratch $TREE/scratch_k19n_$st > $TREE/stage_out/planted_k19n_$st.out 2> $TREE/stage_out/planted_k19n_$st.err
  echo "planted_k19 --nodes scan41J1250 $st exit $? time $(( $(date +%s) - t0 )) s" >> $TREE/stage_out/chain_k19n.log
done
