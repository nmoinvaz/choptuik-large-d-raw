#!/bin/bash
cd ~/Source/choptuik-89c/solver/factored_s
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/Source/out-89c
P=~/Source/venv-1274/bin/python
for D in 50.2759 50.27 50.28; do
  for b in "--unbordered" "--border=27" "--border=24:30"; do
    nice -n 19 $P -u join2_border.py --newton --state=$O/in/z_$D.json --D=$D --ks=100 --K=160 --bits=1000 --delta=1e-3 $b --csv=$O/newton.csv > "$O/newton_${D}_${b//[-=:]/_}.log" 2>&1; echo "exit $?" >> "$O/newton_${D}_${b//[-=:]/_}.log"
  done
done
echo done > $O/newton.done
