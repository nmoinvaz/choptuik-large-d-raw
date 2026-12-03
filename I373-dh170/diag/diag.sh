#!/bin/bash
# step 3 control diagnosis (#373): same profile and code as #91, mapped state under other BLAS settings
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
D=$(dirname "$(readlink -f "$0")")
T=$(mktemp -d)
for pf in gg_D20.0437_M32_Ng64.npz gg_D10_M48_Ng48.npz; do
  echo "## $pf"
  rm -f $T/zref.npz
  for v in "2 default" "1 default" "4 default" "2 Sandybridge" "2 Nehalem"; do
    set -- $v
    if [ $2 = default ]; then unset OPENBLAS_CORETYPE; else export OPENBLAS_CORETYPE=$2; fi
    OMP_NUM_THREADS=$1 OPENBLAS_NUM_THREADS=$1 nice -n 10 $PY -I $D/noise.py $pf $T/zref.npz "thr$1 $2" 2>&1 | tail -1
  done
done
