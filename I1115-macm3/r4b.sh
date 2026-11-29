#!/bin/bash
# #1115 R4, part b on macm3: the roots of refined R1 and K25 (the laptop refused both: its float64 rebuild of their
# saved systems is +5.5% and +10.6% in |F|). One thread, one after the other, cap 8 h each; a refused bracket
# (exit 2) is widened once to (0.02, 0.25).
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3/r4
PY=$HOME/Source/venv-macm3-1058b/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
cd $W || exit 2
echo "r4b start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $R/r4b_driver.log
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/$name.log 2>&1
        local e=$?; echo "exit $e $(date -u '+%F %T')" >> $R/$name.log; return $e; }
for spec in "r1ref 0.06 0.14" "k25ref 0.10 0.22"; do
  set -- $spec
  job root_$1 28800 $PY -u i1101_weakdir.py root $R/$1_it1.npy $2 $3 $R/root_$1.jsonl --tol=1e-6 --b12=rust --b12_threads=1
  if [ $? -eq 2 ]; then echo "$1: refused in ($2, $3); widened to (0.02, 0.25)" >> $R/r4b_driver.log
    job root_$1_wide 28800 $PY -u i1101_weakdir.py root $R/$1_it1.npy 0.02 0.25 $R/root_$1_wide.jsonl --tol=1e-6 --b12=rust --b12_threads=1; fi
done
echo "r4b done $(date -u '+%F %T')" >> $R/r4b_driver.log
exit 0
}
