#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610
for mu in sign shift; do
  for i in 1 2; do
    nice -n 10 ~/venv/bin/python every_m_second_look.py jac --only_s --mutate $mu --centre $R/fine/centre_M9.json --cache ~/out360everyrev/rerun/jacS_${mu}_cache.json --max_jobs 2 --procs 1 > ~/out360everyrev/rerun/jacS_${mu}_run$i.log 2>&1
    rc=$?; echo "only_s $mu invocation $i exit $rc $(date -u +%H:%M)" >> ~/out360everyrev/rerun/jacS_status.txt
    [ $rc -ne 2 ] && break
  done
done
