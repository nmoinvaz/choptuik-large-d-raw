#!/bin/bash
# t5 m504 (stored check above 1e-26): the stored check with --match out (the solver's own arrangement), beside the main run
source ~/Source/venv-55e8acb2/bin/activate
cd ~/Source/choptuik-55e8
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300884375_a320_h22
echo "out start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
nice -n 19 python3 hp/i1274/rii.py $F/chk_out ~/Source/i1274-scratch/in_W66_a320.npz --tilt --check_only --sigma 0 --plan stored --match out --threads 2 > $F/chk_out.log 2>&1
rc=$?
grep -E "\|F\||Error|Traceback" $F/chk_out.log | tail -n 2 >> $F/checks_out.log
echo "out exit $rc $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
