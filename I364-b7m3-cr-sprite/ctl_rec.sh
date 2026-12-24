#!/bin/bash
cd ~/w364cr/solver/proof
R=$HOME/out364cr/cx/flow_cx_2e-9_0.00855.json; O=$HOME/out364cr
P=nice\ -n\ 10\ $HOME/venv/bin/python
run() { local want=$1; shift; $HOME/venv/bin/python b7_M3_complex_check.py compare "$@" | cut -c1-330; rc=${PIPESTATUS[0]}; echo "  -> exit $rc (want $want)"; }
echo "A: 2e-9 sets (base phases, corners, worst-phase corners) against the 2e-9 record"
run 0 --rec=$R --pts=$O/base.json,$O/worst.json --only=p0,p1,p2,p3,c0,c1,wR,winv
echo "B: same, record bounds and radii lowered by 1e-3 of themselves"
run 1 --rec=$R --pts=$O/base.json,$O/worst.json --only=p0,p1,p2,p3,c0,c1,wR,winv --mutate=rec1e-3
echo "C: 1000 x larger (2e-6) same phases, stored 2e-9 record"
run 0 --rec=$R --pts=$O/big.json
echo "D: 1000 x larger, worst-phase corners"
run 1 --rec=$R --pts=$O/worst.json --only=wRb,winvb
echo "E: 250 x larger (5e-7) against the 5e-7 record"
run 0 --rec=$HOME/out364cr/cx/flow_cx_5e-7_0.00855.json --pts=$O/small.json,$O/worst.json --only=p0,p1,p2,p3,c0,c1,wRs,winvs
echo "F: 5e-7 points against the 2e-9 record"
run 1 --rec=$R --pts=$O/small.json,$O/worst.json --only=p0,p1,p2,p3,c0,c1,wRs,winvs
