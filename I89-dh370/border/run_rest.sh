#!/bin/bash
cd ~/Source/choptuik-89c/solver/factored_s
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/Source/out-89c
P=~/Source/venv-1274/bin/python
nice -n 19 $P -u join2_border.py --diag --state=$O/in/Z.json --ks=320 --bits=1700 --from=12 --qmax=40 --csv=$O/diag.csv > $O/diag.log 2>&1; echo "exit $?" >> $O/diag.log
nice -n 19 $P -u join2_border.py --profile --state=$O/in/Z.json --ks=320 --bits=1700 --impulses=X:0:12,X:0:19 --border=none --csv=$O/profile_none.csv > $O/profile_none.log 2>&1; echo "exit $?" >> $O/profile_none.log
nice -n 19 $P -u join2_border.py --profile --state=$O/in/Z.json --ks=320 --bits=1700 --impulses=X:0:12,X:0:19 --border=24:30 --csv=$O/profile_b2430.csv > $O/profile_b2430.log 2>&1; echo "exit $?" >> $O/profile_b2430.log
for D in 50.27 50.2759 50.28; do
  for b in "--unbordered" "--border=27" "--border=24:30"; do
    nice -n 19 $P -u join2_border.py --newton --state=$O/in/z_$D.json --D=$D --ks=100 --K=160 --bits=1000 --delta=1e-3 $b --csv=$O/newton.csv > "$O/newton_${D}_${b//[-=:]/_}.log" 2>&1; echo "exit $?" >> "$O/newton_${D}_${b//[-=:]/_}.log"
  done
done
echo done > $O/rest.done
