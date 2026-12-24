#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD; S=$HOME/out361fd/st; O=$HOME/out361fd/final; mkdir -p $O
run() { name=$1; start=$2; D=$3; shift 3
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $S/$start $D 14 7 --module=$HOME/rev/nk_point.py --procs=1 --out=$O/$name.json "$@" > $O/$name.log 2>&1; echo "$name exit $?" >> $O/summary.txt; }
run P1_D52 D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json
run P2_D502 D502_21_46_502.npz 502 --plant=0.6,0.05,2,$HOME/out361fd/plant_b.json
run P3_Dinf inf.npz inf --plant=0.5,0.05,3,$HOME/out361fd/plant_f.json
for m in Z1 R1 Ae rem eps; do
  run M_$m D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=60 --skip=E,sup,second --mutate=$m
done
run M_cut D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=60 --skip=E,sup,second --dm=4 --d1=3 --mutate=cut
run T_cut D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=60 --skip=E,sup,second --dm=4 --d1=3
