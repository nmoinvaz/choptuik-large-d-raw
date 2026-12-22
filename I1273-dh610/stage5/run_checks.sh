#!/bin/bash
# the planted test, its four controls, the peak control and the table controls: run_checks.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/choptuik-1302b || exit 1
O=~/Source/out-1302b
P=~/Source/venv-1274/bin/python
date -u '+start %F %H:%M' > $O/planted/rc.log
nice -n 19 $P solver/lowD_beta_resolved.py planted > $O/planted/planted.log 2>&1; echo "planted rc $? $(date -u +%H:%M)" >> $O/planted/rc.log
for m in swap design sigma truncated; do
  nice -n 19 $P solver/lowD_beta_resolved.py planted --seeds=5 --mutate=$m > $O/planted/ctl_$m.log 2>&1; echo "$m rc $? $(date -u +%H:%M)" >> $O/planted/rc.log
done
nice -n 19 $P solver/lowD_beta_resolved.py peak --mutate=peak > $O/peak_ctl.log 2>&1; echo "peak-mutate rc $?" >> $O/planted/rc.log
for m in unconverged nomap; do
  nice -n 19 $P solver/lowD_beta_resolved.py table $O/raw $O/states_1302b.csv --out=$O/table_ctl_$m.csv --mutate=$m > $O/ctl_$m.log 2>&1; echo "table-$m rc $? $(date -u +%H:%M)" >> $O/planted/rc.log
done
echo done >> $O/planted/rc.log
