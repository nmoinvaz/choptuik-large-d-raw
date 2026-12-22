#!/bin/bash
# rv364/run.sh: n0_flow.py's check with its 4 mutations, then rows of M = 1, 3, 5, each in its own process; rc.txt has one line per run
cd ~/rv364w/solver/proof; export O=~/rv364out OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PY=$HOME/venv/bin/python
one() { n=$1; shift; s=$(date +%s); timeout 5400 nice -n 5 $PY n0_flow.py "$@" > $O/$n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> $O/rc.txt; }
export -f one
printf '%s\n' "check check --M=1" "mut_fastsign check --M=1 --mutate=fastsign" "mut_noforce check --M=1 --mutate=noforce" "mut_transpose check --M=1 --mutate=transpose" "mut_qscale check --M=1 --mutate=qscale" \
 "M1cert run --M=1 --ustar=0.0081 --cert --out=$O/M1cert.json" | xargs -P 6 -I{} bash -c 'one {}'
echo "checks done $(date -u +%H:%M)" >> $O/rc.txt
printf '%s\n' "M3_0.035 run --M=3 --ustar=0.035 --out=$O/M3_0.035.json" "M3_0.0125 run --M=3 --ustar=0.0125 --out=$O/M3_0.0125.json" "M3_0.0275 run --M=3 --ustar=0.0275 --out=$O/M3_0.0275.json" "M5_0.004 run --M=5 --ustar=0.004 --out=$O/M5_0.004.json" \
 | xargs -P 2 -I{} bash -c 'one {}'
echo "all done $(date -u +%H:%M)" >> $O/rc.txt
