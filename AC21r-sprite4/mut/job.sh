#!/bin/zsh
# usage: job.sh TAG MYMUT THETA_S MODE   (MODE = enclose | selftest | plant)
source VENV/bin/activate
tag="$1"; spec="$2"; th="$3"; mode="$4"
out=REVIEW_OUT/mut/logs/${tag}_th${th}_${mode}
export MYMUT="$spec"
cd REVIEW_CHECKOUT
case "$mode" in
  enclose)  nice -n 10 python REVIEW_OUT/mut/enclose_mut.py enclose --center REVIEW_OUT/runs/centre.json --theta_s $th --out ${out}.json > ${out}.log 2>&1 ;;
  plant)    nice -n 10 python REVIEW_OUT/mut/enclose_mut.py enclose --center REVIEW_OUT/runs/centre.json --theta_s $th --plant 1.0790 --displace 3e-11 --box 1e-10 > ${out}.log 2>&1 ;;
  selftest) nice -n 10 python REVIEW_OUT/mut/enclose_mut.py selftest --quick --theta_s $th > ${out}.log 2>&1 ;;
esac
echo "exit $?" >> ${out}.log
