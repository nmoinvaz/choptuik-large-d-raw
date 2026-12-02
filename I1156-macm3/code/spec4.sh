#!/bin/bash
# #1156: the scaled spectrum at dx 2e-4 (the gate's second resolution), D 4-60, eps 0.5; one BLAS thread, nice 10.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "spec4 start $(date -u '+%Y-%m-%d %H:%M:%S')"
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$PY" code/spec_op.py matter runs/specS_matter_dx2e-4_eps0.5.csv \
  4,14,20.043653,30.068824,40.020065,60.001952 2e-4 > runs/specS_matter_dx2e-4_eps0.5.log 2>&1
echo "specS_matter_dx2e-4_eps0.5 exit $? $(date -u '+%H:%M:%S')"
echo "spec4 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
