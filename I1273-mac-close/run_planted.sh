#!/bin/bash
# the planted test and its four controls, one after another: run_planted.sh CHECKOUT OUTDIR
cd "$1" || exit 1
P=/Users/nathan/venv-314/bin/python
nice -n 10 $P solver/lowD_beta_resolved.py planted > "$2/planted.log" 2>&1; echo "planted rc $?" > "$2/rc.log"
for m in swap design sigma truncated; do
  nice -n 10 $P solver/lowD_beta_resolved.py planted --seeds=5 --mutate=$m > "$2/ctl_$m.log" 2>&1; echo "$m rc $?" >> "$2/rc.log"
done
echo done >> "$2/rc.log"
