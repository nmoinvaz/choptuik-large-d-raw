#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD; S=$HOME/out361fd/st; O=$HOME/out361fd/Esearch; mkdir -p $O
while pgrep -f final.sh > /dev/null; do sleep 20; done
for st in D52_21_46_52:52 D502_21_46_502:502; do f=${st%%:*}; D=${st##*:}
 for lam in 0.3 0.5 0.7 0.9 1.0; do
  n=${D}_$lam
  nice -n 10 ~/venv/bin/python -u nk_point_probe.py $S/$f.npz $D 14 7 --module=$HOME/rev/nk_point.py --plant=$lam,0.02,7,$O/plant_$n.json --cols=2 --procs=1 --skip=sup,second --Ebox=30 --out=$O/$n.json > $O/$n.log 2>&1; echo "$n exit $? $(grep 'E at 200' $O/$n.log | cut -c1-120)" >> $O/summary.txt
 done
done
