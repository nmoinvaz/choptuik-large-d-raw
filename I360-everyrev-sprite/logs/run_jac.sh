#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610
for i in 1 2 3 4; do
  nice -n 10 ~/venv/bin/python every_m_second_look.py jac --centre $R/fine/centre_M9.json --cache ~/out360everyrev/rerun/jac9_cache.json --max_jobs 9 --procs 3 --csv ~/out360everyrev/rerun/jac9.csv > ~/out360everyrev/rerun/jac9_run$i.log 2>&1
  rc=$?; echo "invocation $i exit $rc $(date -u +%H:%M)" >> ~/out360everyrev/rerun/jac9_status.txt
  [ $rc -ne 2 ] && break
done
