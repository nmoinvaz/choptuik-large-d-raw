#!/bin/bash
# near-null direction diagnostics (criteria.md A13), after the reverse march frees its thread
R=$HOME/Source/i1232-raw-stage/I1232-dh370
PY=$HOME/Source/venv-1169/bin/python
SC=$HOME/Source/choptuik-1232/solver/complexd
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while [ "$(systemctl --user is-active i1232-c1up)" = active ]; do sleep 20; done
cd $R
$PY -I $SC/near_null.py inputs/march_N32_real_to5_D5_+0.npz march/pts_A_C1_N32/D5.000000_+0.062500.npz march/pts_A_C1_N32/D5.000000_+0.000000.npz --nv 4 > logs/A_nearnull.log 2>&1
$PY -I $SC/near_null.py inputs/march_N32_real_to5_D5_+0.npz --nv 4 --mutate_w > logs/A_nearnull_control.log 2>&1
echo done >> logs/A_nearnull.log
