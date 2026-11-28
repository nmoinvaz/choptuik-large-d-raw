#!/bin/bash
# #1115 R3 on macm3: refine R2 and chord035 with the double-double residual, then det M roots of the refined state
# and of one more step. Each job is capped (perl alarm). Threads: 2 jobs at a time, 1 thread each.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3
PY=$HOME/Source/venv-macm3-1058b/bin/python
SVD=$HOME/Source/I1110-macm3-local/svd_r0.npz
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
cd $W || exit 2
cap() { local c=$1; shift; perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@"; }
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/r3/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/r3/$name.log 2>&1
        echo "exit $? $(date -u '+%F %T')" >> $R/r3/$name.log; }
echo "r3 start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $R/r3/r3_driver.log
job refine_r2 10800 $PY -u ell_eig_refine.py refine $SVD $R/in/l1kc127k035w2.jsonl $R/in/sol_l1kc127k035w2_D23.0000.npy 23 $R/r3/r2ref.npy --maxit=6 &
job refine_ch 10800 $PY -u ell_eig_refine.py refine $SVD $R/in/sol_chord035_D23.0000.map.json $R/in/sol_chord035_D23.0000.npy 23 $R/r3/chref.npy --maxit=6 &
wait
echo "refine done $(date -u '+%F %T')" >> $R/r3/r3_driver.log
last() { ls $R/r3/$1_it*.npy 2>/dev/null | sed 's/.*_it\([0-9]*\)\.npy/\1/' | sort -n | tail -1; }
for t in r2ref chref; do
  L=$(last $t); [ -z "$L" ] && { echo "no iterates for $t" >> $R/r3/r3_driver.log; continue; }
  P=$((L - 1)); [ $P -lt 0 ] && P=0
  echo "$t: refined it $P, one more step it $L" >> $R/r3/r3_driver.log
  eval "${t}_P=$P; ${t}_L=$L"
done
job root_r2_ref 9000 $PY -u i1101_weakdir.py root $R/r3/r2ref_it${r2ref_P}.npy 0.03 0.17 $R/r3/root_r2_ref.jsonl --tol=1e-6 --b12=rust --b12_threads=1 &
job root_ch_ref 9000 $PY -u i1101_weakdir.py root $R/r3/chref_it${chref_P}.npy 0.03 0.17 $R/r3/root_ch_ref.jsonl --tol=1e-6 --b12=rust --b12_threads=1 &
wait
job root_r2_more 9000 $PY -u i1101_weakdir.py root $R/r3/r2ref_it${r2ref_L}.npy 0.03 0.17 $R/r3/root_r2_more.jsonl --tol=1e-6 --b12=rust --b12_threads=1 &
job root_ch_more 9000 $PY -u i1101_weakdir.py root $R/r3/chref_it${chref_L}.npy 0.03 0.17 $R/r3/root_ch_more.jsonl --tol=1e-6 --b12=rust --b12_threads=1 &
wait
echo "r3 done $(date -u '+%F %T')" >> $R/r3/r3_driver.log
exit 0
}
