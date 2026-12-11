#!/bin/zsh
source VENV/bin/activate
cd REVIEW_OUT/scratch
R=REVIEW_OUT/runs
run() { name=$1; shift; "$@" > $R/verify_$name.log 2>&1; echo "$name exit $?" | tee -a $R/verify_exitcodes.log; }
: > $R/verify_exitcodes.log
run chk_a python chk_a.py
run d3 python d3.py
run chk_c python chk_c.py
run bounds_test python bounds_test.py $R/my_series_rc.json $R/true_values_rc.json
run my_rstar python my_rstar.py
run inside_baseline python check_inside.py $R/my_rstar.json $R/enclose.log
run inside_control_alpha python check_inside.py $R/ctrl_alpha_rstar.json $R/enclose.log
