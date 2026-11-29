#!/bin/bash
# #1115 R5 on macm3: R2 and chord035 (R3's refined it 1) each refined again on its own SVD, then their det M roots.
# Part 1 on one thread now (J, SVD, refinement); the roots wait for r3b.sh to end, then run two at once.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3
Lc=$HOME/Source/I1115-macm3-local
PY=$HOME/Source/venv-macm3-1058b/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
mkdir -p $R/r5 $Lc && cd $W || exit 2
D=$R/r5/r5_driver.log
echo "r5 start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $D
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/r5/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/r5/$name.log 2>&1
        local e=$?; echo "exit $e $(date -u '+%F %T')" >> $R/r5/$name.log; return $e; }
for t in r2 ch; do
  job jac_$t 10800 $PY -u ell_eig_refine.py jac $R/r3/${t}ref_it1.map.json $R/r3/${t}ref_it1.npy 23 $Lc/jac_${t}ref1.npz || { echo "jac $t failed" >> $D; exit 1; }
  job svd_$t 7200 $PY -u ell_eig_refine.py svd $Lc/jac_${t}ref1.npz $Lc/svd_${t}ref1.npz || { echo "svd $t failed" >> $D; exit 1; }
  job refine_$t 3600 $PY -u ell_eig_refine.py refine $Lc/svd_${t}ref1.npz $R/r3/${t}ref_it1.map.json $R/r3/${t}ref_it1.npy 23 $R/r5/${t}own.npy --maxit=6
done
echo "part 1 done $(date -u '+%F %T')" >> $D
( cd $Lc && shasum -a 256 jac_r2ref1.npz svd_r2ref1.npz jac_chref1.npz svd_chref1.npz > $R/r5/local_files.sha256 )
while ! grep -q "r3b done" $R/r3/r3b_driver.log 2>/dev/null; do sleep 120; done
echo "r3b done seen $(date -u '+%F %T')" >> $D
last() { ls $R/r5/$1_it*.npy 2>/dev/null | sed 's/.*_it\([0-9]*\)\.npy/\1/' | sort -n | tail -1; }
for t in r2 ch; do
  L=$(last ${t}own); P=$((L - 1)); [ $P -lt 0 ] && P=0
  echo "${t}own: refined it $P" >> $D
  job root_${t}own 21600 $PY -u i1101_weakdir.py root $R/r5/${t}own_it${P}.npy 0.07 0.10 $R/r5/root_${t}own.jsonl --tol=1e-6 --b12=rust --b12_threads=1 &
done
wait
echo "r5 done $(date -u '+%F %T')" >> $D
exit 0
}
