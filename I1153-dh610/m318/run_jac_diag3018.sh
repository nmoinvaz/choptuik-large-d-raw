#!/usr/bin/env bash
# #1153 diagnostic at the 3.018 fail state (floor_cut after call 2). The planted control is the 3.022 one of the march (march/diag, same code).
# Run as: systemd-run --user --unit=i1153diag3018 --collect bash <this file>
set -u
O=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/m318
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/jac_diag.py $O/m318_D3.0180_M320_fail.npz $O/diag --A 1.45e-3 --threads 6 --gmres 12 --tag diag3018 > $O/diag/i1153diag3018.out 2>&1; echo $? > $O/diag/i1153diag3018.rc
