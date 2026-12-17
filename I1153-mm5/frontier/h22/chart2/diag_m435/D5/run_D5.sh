#!/bin/bash
# D5 (t5 m438): two solves side by side, 10 threads each, nice 10, D4's solve flags, valley replanned at the start state.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; D=$H/chart2/diag_m435; O=$D/D5
PJO=$HOME/Source/i1274-scratch/pjo_d.sh
A_START=$H/W58/nh30909375h22w_D3.009094_M320.npz     # W58's converged old-chart state
B_START=$D/D4/diagD4_D3.009094_M320.npz              # D4's converged new-chart state
FLAGS="--threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30 --replan --hmax 0.05"
mkdir -p $O/D5a $O/D5b
echo "$(date -u '+%H:%M:%S') D5 start: A $A_START sha256 $(shasum -a 256 $A_START | cut -c1-8), B $B_START sha256 $(shasum -a 256 $B_START | cut -c1-8)" >> $O/D5.log
( NICE=10 bash $PJO $O/run_D5a.out $A_START $O/D5a --tag diagD5a --tol_step 1e-30 $FLAGS; echo "$(date -u '+%H:%M:%S') D5a rc $?" >> $O/D5.log ) &
( NICE=10 bash $PJO $O/run_D5b.out $B_START $O/D5b --tag diagD5b --tol_step 1e-36 $FLAGS; echo "$(date -u '+%H:%M:%S') D5b rc $?" >> $O/D5.log ) &
wait
echo "$(date -u '+%H:%M:%S') D5 done" >> $O/D5.log
