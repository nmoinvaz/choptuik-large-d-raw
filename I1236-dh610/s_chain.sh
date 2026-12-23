#!/bin/bash
cd /home/nathan/Source/choptuik-1236/hp
export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/venv-1236/bin/python
O=/home/nathan/Source/out-1236/s32
mkdir -p $O
run() { name=$1; shift; date -u +%H:%M > $O/$name.start; taskset -c 0-3 nice -n 19 $PY s9_check.py --M=32 --out=$O --res=$O "$@" > $O/$name.log 2>&1; echo "exit $?" >> $O/$name.log; }
run rabcd --tests=R,A,B,C,D
run kd2 --tests=KD2
run kd2_gdefect --tests=KD2 --gdefect=1
run kd2_lo --tests=KD2 --lo=1
run db --tests=DB --kdense=1 --ddir=$O/db
