#!/bin/zsh
# usage: job_fix.sh TAG MYMUT THETA_S
source VENV/bin/activate
tag="$1"; spec="$2"; th="$3"
out=REVIEW_OUT/mut/logs_fix/${tag}_th${th}
[ "$spec" = "NONE" ] && spec=""
export MYMUT="$spec"
cd REVIEW_CHECKOUT
nice -n 10 python REVIEW_OUT/mut/enclose_fix.py enclose --center REVIEW_OUT/runs/centre.json --theta_s $th > ${out}.log 2>&1
echo "exit $?" >> ${out}.log
