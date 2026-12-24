#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD; S=$HOME/out361fd/st
run() { name=$1; start=$2; D=$3; shift 3
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $S/$start $D 14 7 --module=$HOME/rev/nk_point.py --cols=120 --procs=4 --skip=E,second --out=$HOME/out361fd/var_$name.json "$@" > ~/out361fd/var_$name.log 2>&1; echo "$name exit $?" >> ~/out361fd/var_summary.txt; }
run tight D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --dm=4 --d1=3
run tight_cut D52_21_46_52.npz 52 --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --dm=4 --d1=3 --mutate=cut
run e500 D502_21_46_502.npz 502 --plant=0.6,0.05,2,$HOME/out361fd/plant_b.json
run strong D52_21_46_52.npz 52 --plant=0.7,0.1,3,$HOME/out361fd/plant_c.json --tol=1e-2
run strong_tight D52_21_46_52.npz 52 --plant=0.7,0.1,3,$HOME/out361fd/plant_c.json --tol=1e-2 --dm=4 --d1=3
