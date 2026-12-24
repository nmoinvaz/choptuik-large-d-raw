cd ~/w361cs/solver/inner_conv
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
PY=~/venv/bin/python
S=~/out361cs/states
L=~/out361cs/controls.log
run() { echo "## $*" >> $L; ( ulimit -v 4500000; nice -n 10 "$@" ) > ~/out361cs/ctl_last.log 2>&1; rc=$?; tail -n 2 ~/out361cs/ctl_last.log >> $L; echo "exit $rc" >> $L; echo >> $L; }
: > $L
run $PY series_second_sympy.py
run $PY series_second_sympy.py --mutate
run $PY series_second.py odecheck --M 21 --J0 46 --D 100 --state $S/inf_M21_J46.npy
run $PY series_second.py odecheck --M 21 --J0 46 --D 100 --mutate omega --state $S/inf_M21_J46.npy
run $PY series_second.py selftest
run $PY series_second.py selftest --mutate=r1
run $PY series_second.py selftest --mutate=eps
run $PY series_second.py selftest --mutate=h
run $PY series_second_tables.py data
run $PY series_second_tables.py data --mutate
run $PY series_second_pair.py $S/inf_M7_J46.npy 7 46 0.2646 0.02 0
run $PY series_second_pair.py $S/inf_M7_J46.npy 7 46 0.2646 0.02 0 --mutate=drop_c
run $PY series_second_backward.py $S/inf_M5_J46.npy 5 46 --rho=0.05
run $PY series_second_backward.py $S/inf_M5_J46.npy 5 46 --rho=0.05 --mutate=norm
run $PY series_second_tails_d.py $S/inf_M9_J46.npy 9 46 0.2646 0.035 0 1000,100
run $PY series_second_tails_d.py $S/inf_M9_J46.npy 9 46 0.2646 0.035 0 1000,100 --mutate=drop
echo done > ~/out361cs/controls.done
