#!/bin/bash
# #1156: spectra at dx 2e-4 (5322 unknowns), one process at nice 10, 2 BLAS threads, each call capped at 1500 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
export VECLIB_MAXIMUM_THREADS=2
echo "spec2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
perl -e 'alarm shift; exec @ARGV or die' 1500 nice -n 10 "$HOME/venv-i358/bin/python" code/spec_op.py matter \
  runs/spec_dx2e-4.csv 20.043653,24,30.068824,40.020065 2e-4 > runs/spec_dx2e-4.log 2>&1
echo "spec_dx2e-4 exit $? $(date -u '+%H:%M:%S')"
exit 0
}
