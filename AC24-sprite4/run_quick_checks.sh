#!/bin/bash
# reruns the quick checks of REPORT.md with exit codes; one process at a time, under nice
source ~/venv/bin/activate
cd ~/outac24
R=~/wac24/solver/harmony/stokes
run() { echo "### $*"; nice -n 10 "$@" > /tmp/q.out 2>&1; code=$?; cat /tmp/q.out | tail -${TAILN:-12} | cut -c1-200; echo "exit code $code"; echo; }
{
date -u '+%Y-%m-%d %H:%M start'
TAILN=14 run python3 -I check_inner.py
TAILN=6 run python3 -I check_inner.py --mutate=c3
TAILN=6 run python3 -I check_inner.py --mutate=cubic
TAILN=3 run python3 -I check_inner.py --selftest
TAILN=14 run python3 -I $R/embedded_eps_n.py selftest
TAILN=8 run python3 -I $R/fit_eps_laws.py selftest
TAILN=4 run python3 -I crosscheck_scipy.py bgp bgp/bgp_g-1_18_n1-39.json
TAILN=4 run python3 -I crosscheck_scipy.py normal normal/normal_k2-145_merged.json
date -u '+%Y-%m-%d %H:%M end'
} > quick_checks.log 2>&1
