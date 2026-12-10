#!/bin/bash
cd ~/Source/choptuik-1236/hp
W=~/Source/i1236-dh370-work/s7
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=8
nice -n 10 ~/Source/venv-1236c/bin/python -I complexd_check.py --M=32 --eta=0.01 --tests=cont --legs=0.04625:0.0625 --out=$W > $W/run3d.log 2>&1
echo "exit $?" >> $W/run3d.log
touch $W/run3d.done
