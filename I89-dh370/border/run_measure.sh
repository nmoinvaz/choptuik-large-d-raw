#!/bin/bash
cd ~/Source/choptuik-89c/solver/factored_s
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/Source/out-89c
P=~/Source/venv-1274/bin/python
for b in 27 24:30 none; do
  extra=""; [ $b = none ] && extra="--rescsv=$O/in/resolvent_hall.csv"
  nice -n 19 $P -u join2_border.py --measure --state=$O/in/Z.json --ks=320 --bits=1700 --border=$b --orders=12,16,19,20,24,27 --fields=Q,P,c,X --comps=0 --rho=0.51,0.54 $extra --csv=$O/measure.csv > $O/measure_$b.log 2>&1
  echo "exit $?" >> $O/measure_$b.log
done
nice -n 19 $P -u join2_border.py --measure --state=$O/in/Z.json --ks=320 --bits=1700 --border=none --orders=19 --fields=X --comps=0 --rho=0.54 --mutate=shift --rescsv=$O/in/resolvent_hall.csv > $O/measure_shift.log 2>&1
echo "exit $?" >> $O/measure_shift.log
