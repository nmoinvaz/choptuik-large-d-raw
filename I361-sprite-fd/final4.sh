#!/bin/zsh
# final runs of the three planted centres at the committed nk_point_probe.py
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; S=$HOME/out361fd/st; O=$HOME/out361fd/final4; mkdir -p $O; rm -f $O/summary.txt
run() { name=$1; start=$2; D=$3; shift 3
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $S/$start $D 14 7 --module=$HOME/rev/nk_point.py --procs=2 --out=$O/$name.json "$@" > $O/$name.log 2>&1; echo "$name exit $?" >> $O/summary.txt; }
run P1_D52 D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --roundcheck=1
run P2_D502 D502_21_46_502.npz 502 --plant=0.6,0.05,2,$HOME/out361fd/plant_b.json --roundcheck=1
run P3_Dinf inf.npz inf --plant=0.5,0.05,3,$HOME/out361fd/plant_f.json --roundcheck=1
