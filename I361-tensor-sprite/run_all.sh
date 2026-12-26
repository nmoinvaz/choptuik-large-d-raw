#!/bin/bash
# runs every check and control once and logs the exit code and the decisive line
export OMP_NUM_THREADS=1
cd ~/wtensor/solver/inner_conv
S=$HOME/outtensor/states
run() { out=$(nice -n 10 ~/venv/bin/python mode_tensor.py "$@" 2>&1); rc=$?; echo "exit $rc : mode_tensor.py $*"; echo "$out" | grep -E "PASS|FAILED|\[ok\]|\[FAIL\]|lam|winding|eigenvalue" | tail -4 | cut -c1-230; }
run eqs
run eqs --mutate=angular
run eqs --only=2 --mutate=coord
run flat
run flat --mutate=angular
run flat --mutate=parity
for f in first_inf first_200 second_inf; do run zero $S/$f.npz; done
run zero $S/first_inf.npz --mutate=parity
run resid 2 200 --states=$S --J=30 --M=11
run resid 10 200 --states=$S --J=30 --M=11 --lam=-10
run resid 3 1114 --states=$S --J=30 --M=11 --lam=-3
run resid 2 200 --states=$S --J=30 --M=11 --parity=odd --lam=-2.0085
run resid 2 200 --states=$S --J=30 --M=11 --mutate=angular
run count 0 inf --states=$S --parity=odd --want=1
run count 0 inf --states=$S --parity=odd --want=2
