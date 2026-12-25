#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610
O=~/out360everyrev/rerun
for i in 1 2 3 4; do
  nice -n 10 ~/venv/bin/python every_m_second_look.py jac --centre $R/fine/centre_M9.json --fd_only --habs --h 1e-16 --cache $O/jac9B2.json --max_jobs 9 --procs 3 --csv $O/jac9B2.csv > $O/jac9B2_run$i.log 2>&1
  rc=$?; echo "B2 invocation $i exit $rc $(date -u +%H:%M)" >> $O/jac9_status3.txt
  [ $rc -ne 2 ] && break
done
nice -n 10 ~/venv/bin/python every_m_second_look.py weak --centre $R/fine/centre_M9.json --cols_cache $O/jac9B2.json --h_cols 1e-16 --t 1e-16 --nweak 4 --cache $O/jac9W2.json --max_jobs 9 --procs 3 --csv $O/jac9W2.csv > $O/jac9W2.log 2>&1
echo "weak exit $? $(date -u +%H:%M)" >> $O/jac9_status3.txt
