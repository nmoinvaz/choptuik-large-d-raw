#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD
for m in none Z1 R1 Ae rem cut; do
  A=(--module=$HOME/rev/nk_point.py --plant=0.4,0.05,1,$HOME/out361fd/plant_a.json --cols=60 --procs=4 --skip=E,second --out=$HOME/out361fd/mut_$m.json)
  [[ $m != none ]] && A+=(--mutate=$m)
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $HOME/out361fd/st/D52_21_46_52.npz 52 14 7 $A > ~/out361fd/mut_$m.log 2>&1; echo "$m exit $?" >> ~/out361fd/mut_summary.txt
done
