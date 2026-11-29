#!/bin/bash
# #1115 R5, part b (t5's word, 2026-11-29: 5 threads for about 3 h): when r5.sh's part 1 (J, SVD, refinement) is done,
# stop r5.sh (then only waiting for r3b.sh) and run the two roots now, one thread each.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3
PY=$HOME/Source/venv-macm3-1058b/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
cd $W || exit 2
D=$R/r5/r5_driver.log
while ! grep -q "part 1 done" $D 2>/dev/null; do sleep 60; done
pkill -f "bash r5.sh"
echo "r5.sh stopped after part 1 by r5b.sh $(date -u '+%F %T'); the roots start now on t5's word" >> $D
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/r5/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/r5/$name.log 2>&1
        local e=$?; echo "exit $e $(date -u '+%F %T')" >> $R/r5/$name.log; return $e; }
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
