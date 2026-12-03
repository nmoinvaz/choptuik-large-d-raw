#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/b6p
PY=/Users/nathan/venv-314/bin/python
run() { local tag=$1; shift; nice -n 10 timeout 1800 $PY check_b6p_full.py "$@" > check_$tag.log 2>&1; echo "$tag exit $? $(date -u '+%H:%M')"; }
echo "$(date -u '+%Y-%m-%d %H:%M') start"
run docs --part=docs
run docs_input --part=docs --mut=input
run order --part=order --out=order.csv
run order_rho1 --part=order --mut=rho1
run uniform --part=uniform --out=uniform.csv
run uniform_weight --part=uniform --mut=weight
run uniform_ell --part=uniform --mut=ell
run uniform_loose --part=uniform --mut=loose
run direct --part=direct
run direct_bsign --part=direct --mut=bsign
echo "$(date -u '+%Y-%m-%d %H:%M') done"
} > /Users/nathan/Source/choptuik-1135/lean/scratch1135/b6p/run_check.log 2>&1
exit
