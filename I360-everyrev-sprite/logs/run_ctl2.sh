#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610
O=~/out360everyrev/rerun
for mu in shift sign; do
  nice -n 10 ~/venv/bin/python every_m_second_look.py jac --only_s --mutate $mu --centre $R/fine/centre_M9.json --cache $O/jacS_${mu}.json --procs 3 > $O/jacS_${mu}.log 2>&1
  echo "only_s mutate $mu exit $? $(date -u +%H:%M)" >> $O/jacS_status.txt
done
