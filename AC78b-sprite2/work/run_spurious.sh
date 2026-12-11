#!/bin/bash
source ~/venv/bin/activate
cd ~/wac78b/solver/matter
out=~/outac78b/spurious.csv
for spec in "EC 1/3 $HOME/outac78/ec/ec_k13_za05_d20.json" "A 0.01 $HOME/outac78/hA/A/k0.01.json" "A 0.05 $HOME/outac78/hA/A/k0.05.json" "A 0.1 $HOME/outac78/hA/A/k0.1.json" "B 0.01 $HOME/outac78/hB/B/k0.01.json" "B 0.05 $HOME/outac78/hB/B/k0.05.json" "B 0.1 $HOME/outac78/hB/B/k0.1.json"; do
  set -- $spec
  nice -n 10 python -u fluid_css_spurious.py $1 $2 $3 $out 80 120 160 200 > ~/outac78b/counts/logs/spurious_$1_k${2//\//_}.log 2>&1
  echo "exit $? $spec" >> ~/outac78b/counts/logs/spurious_exit.txt
done
