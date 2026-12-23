#!/bin/bash
# #1326: release harmonic 13 from a harmonic 11 state, to compare the change of Delta with the held solution's first-order step.
# h13test.sh D STATE CAP_SECONDS   (in h13_z1/D<D>/)
set -u
S=$(cd "$(dirname "$0")" && pwd); PY=/Users/nathan/Source/venv-1326t/bin/python
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Source/choptuik-1326t5/hp || exit 1
O=$S/h13_z1/D$1; mkdir -p $O
timeout $3 $PY -u form_s.py release_ls $S/$2 $O --harm 13 --kmax 13 --jac qq --res od --tol 1e-44 --tol_h 1e-24 --ddelta 1e-14 \
  --it_in 40 --own 1 --threads 4 --outer 4 --inner_chord 0 --commit $(git rev-parse --short=8 HEAD) > $O/rls.log 2>&1
echo "h13test D $1 rc $? $(date -u '+%H:%M:%S')"
grep -E "^  h13 outer" $O/rls.log | cut -c1-260
