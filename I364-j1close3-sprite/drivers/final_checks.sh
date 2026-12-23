#!/bin/bash
cd ~/w364x/solver/proof
R=~/raw364x/I364-j1close3-sprite
PY=~/venv/bin/python
L=~/out364x/final_checks.log
: > $L
run() { echo "\$ $*" >> $L; "$@" > /tmp/fc.out 2>&1; rc=$?; tail -2 /tmp/fc.out | cut -c1-230 >> $L; echo "exit $rc" >> $L; echo >> $L; }
run $PY b5_system.py --M=3
run $PY b5_system.py --M=3 --mutate=t5
run $PY b5_system.py --M=3 --mutate=cvt
run $PY j1_close_M3.py counts --M=3
run $PY j1_close_M3.py counts --M=1
run $PY j1_close_M3.py pi --M=3
run $PY j1_close_M3.py pi --M=1
run $PY j1_close_M3.py pi --M=3 --mutate=c7
run $PY j1_close_M3.py seg --u=0.00855 --out=/tmp/seg_chk.json
run $PY j1_close_M3.py flows --out=/tmp/eps_chk.json
run $PY j1_close_M3.py inputs --h2=j1_close_M3_h2.json --out=/tmp/in_chk.json
run $PY j1_close_M3.py h2 --path=$R/h2/path_A.json,$R/h2/path_B.json,$R/h2/path_0.0045.json --out=/tmp/h2_chk.json
run $PY j1_close_M3.py h2 --orig --path=$R/h2/path_A.json,$R/h2/path_B.json,$R/h2/path_0.0045.json --out=/tmp/h2o_chk.json
run $PY j1_close_M3.py peak --targets=0.0058 --out=/tmp/peak_chk.json
run $PY j1_close_M3.py peak --targets=0.0030 --mutate=xball --out=/tmp/peak_chk2.json
C="close --seg=j1_close_M3_seg_0.0045.json,j1_close_M3_seg_0.0072.json,j1_close_M3_seg_0.00855.json --flows=j1_close_M3_flow_0.0045.json,j1_close_M3_flow_0.0072.json,j1_close_M3_flow_0.00855.json --eps=j1_close_M3_eps.json --inputs=j1_close_M3_inputs.json --h2=j1_close_M3_h2.json --peak=j1_close_M3_peak.json --jarc=b8m3_lcj_arc_M3_L82.json"
run $PY j1_close_M3.py $C
for m in pad eps groen slow slow6; do run $PY j1_close_M3.py $C --mutate=$m; done
run $PY j1_close_M3.py $C --path=$R/h2/path_A.json,$R/h2/path_B.json,$R/h2/path_0.0045.json
run $PY j1_close_M3.py control --M=1 --flow=j1_close_M3_m1_flow.json --inputs=j1_close_M3_m1_inputs.json
run $PY j1_close_M3.py control --M=1 --mutate=eps --flow=j1_close_M3_m1_flow.json --inputs=j1_close_M3_m1_inputs.json
run $PY j1_close_M3.py scan --dirs=$R/scan/L78,$R/scan/L76,$R/scan/L74,$R/scan/L73,$R/scan/L72,$R/scan/L70 --out=/tmp/scan_chk.json
echo DONE >> $L
