#!/bin/bash
cd ~/w1326h/solver/inner_pert
Z=~/raw1326/r/I1272-mac-mp/m5/zero.json; O=~/out1326h/m5
PY=~/venv/bin/python
while [ ! -f $O/sens_real_dA1e-15.json ]; do sleep 5; done
nice -n 10 $PY growth_mp.py det 5 "2.1780439223,1.2093403035;2.1780449223,1.2093403035" --zero=$Z --prec=128 --p=100 --out=$O/sens_pair_A0.json > $O/sens_pair_A0.log 2>&1 &
nice -n 10 $PY growth_mp.py det 5 "2.1780439223,1.2093403035" --dA=1e-15 --zero=$Z --prec=128 --p=100 --out=$O/sens_pair_dA1e-15.json > $O/sens_pair_dA1e-15.log 2>&1 &
wait
