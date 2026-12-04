#!/bin/bash
# the three stages of step 5 chained (one work copy, one raw folder), as the mm5 MC rerun did; stops after a stage whose steps are not all as expected
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/step5-main2
PY=$HOME/Source/venv-i800/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd $HOME/Source/choptuik-s5main2/solver/proof || exit 9
for st in 1 2 3; do
  echo "$(date -u '+%F %T') stage $st start"
  $PY step5_run.py $st --commit=${COMMIT:?} --work=$S/s5_main2work --raw=$R --py=$PY --jobs=4 --rawrepo=$HOME/Source/choptuik-large-d-raw
  rc=$?
  echo "$(date -u '+%F %T') stage $st rc $rc"
  [ $rc -eq 0 ] || exit $rc
done
echo "$(date -u '+%F %T') chain done"
