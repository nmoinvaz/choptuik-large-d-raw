#!/bin/bash
cd ~/w1326h/solver/inner_pert
Z=~/raw1326/r/I1272-mac-mp/m5/zero.json; O=~/out1326h/m5
PY=~/venv/bin/python
nice -n 10 $PY growth_mp.py det 5 "0.5,0;1.5,0" --zero=$Z --prec=128 --p=100 --out=$O/det_prec128.json > $O/det_prec128.log 2>&1
nice -n 10 $PY growth_mp.py det 5 "0.5,0;1.5,0" --zero=$Z --prec=160 --p=110 --out=$O/det_prec160.json > $O/det_prec160.log 2>&1
nice -n 10 $PY growth_mp.py det 5 "2.0108570875,0" --dA=1e-15 --zero=$Z --prec=128 --p=100 --out=$O/sens_real_dA1e-15.json > $O/sens_real_dA1e-15.log 2>&1
