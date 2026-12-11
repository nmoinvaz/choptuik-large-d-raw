#!/bin/bash
# Mac rerun of the r(3) enclosure: name, expected exit, arguments
S=SCRATCH
export PATH=$HOME/Source/venv-md720/bin:$PATH
cd $S/w21
C=solver/proof/implosion_r_enclose.py; O=$S/r21
run() { n=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 python3 $C "$@" > $O/$n.log 2>&1; rc=$?; echo "$n rc $rc want $want $([ $rc = $want ] && echo OK || echo MISMATCH) $(( $(date +%s)-t0 )) s" >> $O/summary.txt; }
: > $O/summary.txt
run selftest 0 selftest
run center 0 center --out $O/centre.json
run enclose 0 enclose --center $O/centre.json --out $O/enclose.json
run plant_1790 0 enclose --center $O/centre.json --plant 1.0790 --displace 3e-11 --box 1e-10 --rounds 8
run displace_plus 0 enclose --center $O/centre.json --displace 3e-11 --box 1e-10 --rounds 8
run mut_ode_c2 0 enclose --center $O/centre.json --mutate ode_c2 --expect-fail
run plant_k_sign 1 enclose --center $O/centre.json --plant 1.0790 --displace 3e-11 --box 1e-10 --rounds 8 --mutate k_sign
run plant_k_noB 1 enclose --center $O/centre.json --plant 1.0790 --displace 3e-11 --box 1e-10 --rounds 8 --mutate k_noB
echo "done $(date -u +%H:%M)" >> $O/summary.txt
