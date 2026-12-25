#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610
O=~/out360everyrev/rerun
for run in B C; do
  if [ $run = B ]; then extra=""; else extra="--rs 0.0035 --K 110 --dphi 0.04 --qr 0.04"; fi
  for i in 1 2 3 4; do
    nice -n 10 ~/venv/bin/python every_m_second_look.py jac --centre $R/fine/centre_M9.json --fd_only --habs --h 1e-20 $extra --cache $O/jac9$run.json --max_jobs 9 --procs 3 --csv $O/jac9$run.csv > $O/jac9${run}_run$i.log 2>&1
    rc=$?; echo "run $run invocation $i exit $rc $(date -u +%H:%M)" >> $O/jac9_status2.txt
    [ $rc -ne 2 ] && break
  done
done
