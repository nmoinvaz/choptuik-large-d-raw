#!/bin/bash
# t5 m524: the stored check with --match out (the solver's own arrangement), beside the main run
source ~/Source/venv-i1239ctl/bin/activate
cd ~/Source/i1239-ctl
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300696875_a320_h21
echo "out start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
nice -n 19 python3 hp/i1274/rii.py $F/chk_out ~/Source/i1274-scratch/in_W126_a320.npz --tilt --check_only --sigma 0 --plan stored --match out --threads 2 > $F/chk_out.log 2>&1
rc=$?
grep -E "\|F\||Error|Traceback" $F/chk_out.log | tail -n 2 >> $F/checks_out.log
echo "out exit $rc $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
