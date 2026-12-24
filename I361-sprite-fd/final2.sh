#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; S=$HOME/out361fd/st; O=$HOME/out361fd/final; mkdir -p $O
run() { name=$1; start=$2; D=$3; shift 3
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $S/$start $D 14 7 --module=$HOME/rev/nk_point.py --procs=1 --out=$O/$name.json "$@" > $O/$name.log 2>&1; echo "$name exit $?" >> $O/summary2.txt; }
run P3_Dinf inf.npz inf --plant=0.5,0.05,3,$HOME/out361fd/plant_f.json --roundcheck=1
run P1_round D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=20 --skip=E,sup,second --roundcheck=1
run M_round D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=20 --skip=E,sup,second --roundcheck=1 --mutate=round
run M_sym D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=60 --skip=E,sup,second --mutate=sym
