#!/usr/bin/env bash
# #1153 diagnostics at the 3.030 fail state (t5's (3) and (4)), then the planted control at the 3.031 state.
# Run as: systemd-run --user --unit=i1153diag --collect bash <this file>
set -u
P=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd $HOME/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/jac_diag.py $P/p5x_D3.0300_M320_fail.npz $P/diag --A 2.5e-3 --threads 10 --gmres 12 --tag diag030 > $P/i1153diag030.out 2>&1; echo $? > $P/i1153diag030.rc
nice -n 10 python3 i1153/jac_diag.py $P/p5x_D3.0310_M320.npz $P/diag --A 2.5e-3 --threads 10 --perturb 1e-7 --gmres 0 --tag diag031c > $P/i1153diag031c.out 2>&1; echo $? > $P/i1153diag031c.rc
