#!/bin/bash
cd ~/Source/choptuik-89c/solver/factored_s
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/Source/out-89c
P=~/Source/venv-1274/bin/python
for b in 24:30 none; do
  nice -n 19 $P -u join2_border.py --measure --state=$O/in/Z.json --ks=320 --bits=1700 --border=$b --orders=12,19 --fields=X --comps=0 --rho=0.51,0.54,0.57,0.6,0.64,0.68,0.72 --csv=$O/rho_scan_${b/:/_}.csv > $O/rho_scan_${b/:/_}.log 2>&1; echo "exit $?" >> $O/rho_scan_${b/:/_}.log
done
echo done > $O/rho.done
