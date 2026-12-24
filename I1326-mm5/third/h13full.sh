#!/bin/bash
# #1326: free harmonic 13 at D by a full solve from the held solution, to test the held solution's first-order step of Delta.
# The residual at the held solution is already under the walk's 1e-44, hence --tol 1e-75.
# h13full.sh D STATE   (in h13_z1/D<D>_full/)
set -u
S=$(cd "$(dirname "$0")" && pwd); PY=/Users/nathan/Source/venv-1326t/bin/python
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Source/choptuik-1326t5/hp || exit 1
O=$S/h13_z1/D$1_full; mkdir -p $O
KS=$($PY -c "import sys; sys.path.insert(0,'.'); from octo_corrector import load_o; print(load_o('$S/$2')[1]['ks'])")
$PY -u form_s.py jump $O --D $1 --states_s $S/$2 --deg 0 --mob 8 --kfreeze 13 --ks $KS --kc 220 --delta fit --segs_from $S/$2 \
  --tol 1e-75 --it_max 6 --own 1 --jac qq --res od --threads ${THREADS:-4} --disc 0 --ham 0 --commit $(git rev-parse --short=8 HEAD) > $O/jump.log 2>&1
echo "h13full D $1 rc $? $(date -u '+%H:%M:%S')"
grep -E 'start: max|  it [0-9]+:|end state|converged' $O/jump.log | cut -c1-240
