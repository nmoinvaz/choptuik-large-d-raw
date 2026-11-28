#!/bin/bash
# #1115 R4 on macm3: the state-clean kappa series at k_c 127, D 23. Refine R0, R1, K25 with the double-double residual
# (as R3), then det M's root at each refined state; a bracket without a sign change (exit 2) is widened once to
# (0.02, 0.25). Two jobs at a time, 1 thread each, each capped.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3
PY=$HOME/Source/venv-macm3-1058b/bin/python
SVD=$HOME/Source/I1110-macm3-local/svd_r0.npz
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
mkdir -p $R/r4 && cd $W || exit 2
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/r4/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/r4/$name.log 2>&1
        local e=$?; echo "exit $e $(date -u '+%F %T')" >> $R/r4/$name.log; return $e; }
echo "r4 start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $R/r4/r4_driver.log
job refine_r0 5400 $PY -u ell_eig_refine.py refine $SVD $R/in/l1kc127k070w2.jsonl $R/in/sol_l1kc127k070w2_D23.0000.npy 23 $R/r4/r0ref.npy --maxit=6 &
job refine_r1 5400 $PY -u ell_eig_refine.py refine $SVD $R/in/l1kc127k050m3.jsonl $R/in/sol_l1kc127k050m3_D23.0000.npy 23 $R/r4/r1ref.npy --maxit=6 &
wait
job refine_k25 5400 $PY -u ell_eig_refine.py refine $SVD $R/in/l1kc127k025mm5.jsonl $R/in/sol_l1kc127k025mm5_D23.0000.npy 23 $R/r4/k25ref.npy --maxit=6
echo "refine done $(date -u '+%F %T')" >> $R/r4/r4_driver.log
last() { ls $R/r4/$1_it*.npy 2>/dev/null | sed 's/.*_it\([0-9]*\)\.npy/\1/' | sort -n | tail -1; }
root() { local t=$1 lo=$2 hi=$3; local L=$(last $t); [ -z "$L" ] && { echo "no iterates for $t" >> $R/r4/r4_driver.log; return; }
         local P=$((L - 1)); [ $P -lt 0 ] && P=0
         echo "$t: refined it $P (bracket $lo $hi)" >> $R/r4/r4_driver.log
         job root_${t} 14400 $PY -u i1101_weakdir.py root $R/r4/${t}_it${P}.npy $lo $hi $R/r4/root_${t}.jsonl --tol=1e-6 --b12=rust --b12_threads=1
         if [ $? -eq 2 ]; then echo "$t: no sign change in ($lo, $hi); widened to (0.02, 0.25)" >> $R/r4/r4_driver.log
           job root_${t}_wide 14400 $PY -u i1101_weakdir.py root $R/r4/${t}_it${P}.npy 0.02 0.25 $R/r4/root_${t}_wide.jsonl --tol=1e-6 --b12=rust --b12_threads=1; fi; }
root r0ref 0.02 0.08 &
root r1ref 0.06 0.14 &
wait
root k25ref 0.10 0.22
echo "r4 done $(date -u '+%F %T')" >> $R/r4/r4_driver.log
exit 0
}
