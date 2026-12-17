#!/bin/bash
# restart from the state saved after step 2 (t5, hc m380): one Newton step, then the factor and the iterations, as the main run
source ~/Source/venv-55e8acb2/bin/activate
cd ~/Source/choptuik-55e8
R=~/Source/choptuik-large-d-raw/I1274-dh370/d300915625_m320_h22/restart1
Z=$R/input_after_step2.npz
SG=9.06159
echo "$(date -u '+%H:%M:%S') input sha256 $(sha256sum $Z | cut -d' ' -f1)" >> $R/probe_stop.txt
/usr/bin/time -v nice -n 10 timeout 48h python3 hp/i1274/rii.py $R/rii_m320_block $Z --tilt --storage block --plan stored --sigma $SG --threads 10 --tol 1e-15 --max_it 16 --newton 1 --compare --save $R/run_newton.npz > $R/run.log 2>&1
echo "main exit $?" >> $R/probe_stop.txt
