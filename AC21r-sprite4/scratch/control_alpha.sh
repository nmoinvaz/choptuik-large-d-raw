#!/bin/zsh
source VENV/bin/activate
cd REVIEW_OUT/scratch
export MY_ALPHA_SHIFT=1e-30
nice -n 10 python truth_series2.py 1500 1250 1.079404393314556919795892437350991368813 REVIEW_OUT/runs/ctrl_alpha_c.json > /dev/null 2>&1
nice -n 10 python truth_series2.py 1500 1250 1.079404393314556919795892437350991368813000000001 REVIEW_OUT/runs/ctrl_alpha_h.json > /dev/null 2>&1
unset MY_ALPHA_SHIFT
nice -n 10 python my_rstar2.py REVIEW_OUT/runs/ctrl_alpha_c.json REVIEW_OUT/runs/ctrl_alpha_h.json REVIEW_OUT/runs/ctrl_alpha_rstar.json > REVIEW_OUT/runs/ctrl_alpha.log 2>&1
echo "exit $?" >> REVIEW_OUT/runs/ctrl_alpha.log
