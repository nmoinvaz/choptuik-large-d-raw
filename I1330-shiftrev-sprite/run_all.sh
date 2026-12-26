#!/bin/bash
# usage: run_all.sh ; runs every command of mode_shift_review.py and its mutations, one process at a time, exit codes to ~/outshiftrev/exits.txt
cd ~/wshiftrev/solver/inner_conv
ST=~/outshiftrev/states/second_inf.npz
export OMP_NUM_THREADS=2
run() { name="$1"; shift; ( ulimit -v 3000000; nice -n 10 ~/venv/bin/python mode_shift_review.py "$@" > ~/outshiftrev/log_$name.log 2>&1 ); echo "mode_shift_review.py $* : exit $?" >> ~/outshiftrev/exits.txt; }
: > ~/outshiftrev/exits.txt
run limit limit; run limit_sigma limit --mutate=sigma; run limit_w limit --mutate=w
run prop prop; for m in sign sigma coef gauge shift; do run prop_$m prop --mutate=$m; done
run selfsim selfsim; run selfsim_shift selfsim --mutate=shift
run tensor tensor; run tensor_angular tensor --mutate=angular; run tensor_l tensor --mutate=l
run modes modes $ST; run modes_shift modes $ST --mutate=shift; run modes_res modes $ST --mutate=res; run modes1 modes ~/outshiftrev/states/first_inf.npz --solution=1 --M=17; run modes1_shift modes ~/outshiftrev/states/first_inf.npz --solution=1 --M=17 --mutate=shift
run modes3 modes ~/outshiftrev/states/third_inf.npz --solution=3 --J=64 --M=15 --tol=1e-4; run modes3_shift modes ~/outshiftrev/states/third_inf.npz --solution=3 --J=64 --M=15 --tol=1e-4 --mutate=shift
echo ALLDONE >> ~/outshiftrev/exits.txt
