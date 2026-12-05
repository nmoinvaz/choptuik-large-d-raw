#!/bin/bash
# #1098 far points (coordinator, 2026-11-28): ladder_fit.py's planted calibration (truths T1-T5, sigma 1e-25, 20 seeds)
# on the 20-point ladder of record and on it extended by the far points under way (D 10000, 20000, 50000), by D 100000,
# and by D 16000, 32000, 50000 and 100000. Each far point's rel is 0.7 (D 4628-8000's were 0.63-1.5). From main's hp/.
{
cd $HOME/Source/choptuik-large-d/hp || exit 1
O=$HOME/Source/choptuik-large-d-raw-1088a/I1098-mac-a/far_calib
PY=$HOME/venv-314/bin/python3
D20=250.0,300.0,360.0,432.0,519.0,622.0,747.0,896.0,1000.0,1291.0,1549.0,2000.0,2231.0,2828.0,3214.0,4000.0,4628.0,5555.0,6666.0,8000.0
R20=2.1,1.7,1.7,1.3,0.91,1.6,0.73,0.68,0.47,0.78,0.66,0.65,0.66,0.65,1.3,0.64,1.5,0.63,0.64,0.7
run() {  # NAME EXTRA_D EXTRA_REL
  timeout 10800 nice -n 10 $PY ladder_fit.py planted --ladders=X --D=$D20$2 --rel=$R20$3 --sigmas=1e-25 --seeds=20 --out=$O/$1.json > $O/$1.log 2>&1
  echo "$1 rc $? $(date -u +%H:%M:%S)" >> $O/run.log
}
date -u "+start %Y-%m-%d %H:%M:%S UTC" > $O/run.log
run x20 "" ""
run x23 ",10000.0,20000.0,50000.0" ",0.7,0.7,0.7"
run x24 ",10000.0,20000.0,50000.0,100000.0" ",0.7,0.7,0.7,0.7"
run x24b ",16000.0,32000.0,50000.0,100000.0" ",0.7,0.7,0.7,0.7"
echo "done $(date -u +%H:%M:%S)" >> $O/run.log
exit
}
