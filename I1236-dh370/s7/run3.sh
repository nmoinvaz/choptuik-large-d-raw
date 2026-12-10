#!/bin/bash
cd ~/Source/choptuik-1236/hp
W=~/Source/i1236-dh370-work/s7
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=8
nice -n 10 ~/Source/venv-1236c/bin/python -I complexd_check.py --M=32 --eta=0.01 --tests=cr,pred,newton --out=$W > $W/run3a.log 2>&1
echo "exit $?" >> $W/run3a.log
touch $W/run3a.done
if grep -q "^PASS cr" $W/run3a.log && grep -q "^PASS pred" $W/run3a.log; then
  nice -n 10 ~/Source/venv-1236c/bin/python -I complexd_check.py --M=32 --eta=0.01 --tests=cont --out=$W > $W/run3b.log 2>&1
  echo "exit $?" >> $W/run3b.log
else
  echo "cr or pred did not pass: cont not run" > $W/run3b.log
fi
touch $W/run3b.done
