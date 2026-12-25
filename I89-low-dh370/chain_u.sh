#!/bin/bash
cd /home/nathan/Source/choptuik-89low/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326m/bin/python
O=/home/nathan/Source/out-89low/states
nice -n 19 $PY conv.py zero first 40 0.06 5,9 --out=$O/z0.npz
nice -n 19 $PY conv.py go $O/z0.npz 9:60:0.05:inf,13:90:0.05:inf,13:90:0.05:1000,13:90:0.05:300,13:90:0.05:200,13:90:0.05:150,13:90:0.05:100,13:90:0.05:80,13:90:0.05:70,13:90:0.05:60,13:90:0.05:50,13:90:0.05:45,13:90:0.05:40 --name=first --out=$O/u
echo exit $?
