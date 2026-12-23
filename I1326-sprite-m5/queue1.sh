#!/bin/bash
# one-process queue after the pair root: roots at xi1 0.17, sensitivity, reflect mutation
cd ~/w1326h/solver/inner_pert
Z=~/raw1326/r/I1272-mac-mp/m5/zero.json; O=~/out1326h/m5
PY=~/venv/bin/python
nice -n 10 $PY growth_mp.py root 5 2.0108570875,0 --real=1 --h=0.001 --zero=$Z --xi1=0.17 --prec=128 --p=100 --out=$O/root_real_xi0.17.json > $O/root_real_xi0.17.log 2>&1
nice -n 10 $PY growth_mp.py det 5 "2.0108570875,0;2.0108670875,0" --zero=$Z --prec=128 --p=100 --out=$O/sens_real_A0.json > $O/sens_real_A0.log 2>&1
nice -n 10 $PY growth_mp.py det 5 "2.0108570875,0" --dA=1e-12 --zero=$Z --prec=128 --p=100 --out=$O/sens_real_dA1e-12.json > $O/sens_real_dA1e-12.log 2>&1
nice -n 10 $PY growth_mp.py check 5 --zero=$Z --mutate=reflect --prec=128 --p=100 --procs=1 > $O/check5_z2_reflect.log 2>&1; echo "exit $?" >> $O/check5_z2_reflect.log
