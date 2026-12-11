#!/bin/bash
# Mac rerun of the ac75d checks: name, expected exit, command
S=SCRATCH
export PATH=$HOME/Source/venv-md720/bin:$PATH NR2_RAW=RAW
cd $S/w75d/solver/harmony/implosion/nr2
run() { n=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $S/r75d/$n.out 2>&1; rc=$?; echo "$n rc $rc want $want $([ $rc = $want ] && echo OK || echo MISMATCH) $(( $(date +%s)-t0 )) s" >> $S/r75d/summary.txt; }
: > $S/r75d/summary.txt
run derive 0 python3 -I derive.py
run derive_coupling 1 python3 -I derive.py --mutate=coupling
run ss3 0 python3 -I ss_profile.py --n 3
run ss3_alpha 1 python3 -I ss_profile.py --n 3 --mutate=alpha
run radial3 0 python3 -I radial_check.py --n 3
run exact_polished 0 python3 -I exact_polished.py
run compare 0 python3 -I compare.py --md $S/r75d/compare.md
run colloc_coupling3 1 python3 -I colloc.py --exact --n 3 --mutate=coupling
run controls3 0 python3 -I controls.py --n 3
echo "done $(date -u +%H:%M)" >> $S/r75d/summary.txt
