#!/usr/bin/env bash
# #1153 step 1: tol_check.py on the converged D 3.0425 M 320 state, then its control (--no_tol_check)
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate
S=$RAW/selftest_p4
nice -n 10 python3 -I i1153/tol_check.py $RAW/pilot_D3.0425_M320.npz $S/tol_pos --timeout 600 > $S/tol_check.log 2>&1; echo $? > $S/tol_check.rc
nice -n 10 python3 -I i1153/tol_check.py $RAW/pilot_D3.0425_M320.npz $S/tol_ctl --timeout 420 --no_tol_check > $S/tol_check_control.log 2>&1; echo $? > $S/tol_check_control.rc
