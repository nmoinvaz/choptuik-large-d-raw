#!/bin/bash
# #1326: is the first-order shift from releasing harmonics to KF real or rounding noise? The held solve is converged again
# to --tol 1e-58 (from 1e-39 to 1e-46), then the shift is taken at kfreeze 13 and, from that same solution, at 21.
# noise.sh D:STATE ...   (in noise_z1/D<D>_kf<KF>/; env KFS, default "13 21")
set -u
S=$(cd "$(dirname "$0")" && pwd); PY=/Users/nathan/Source/venv-1326t/bin/python
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Source/choptuik-1326t5/hp || exit 1
for A in "$@"; do
  IFS=: read -r D F <<< "$A"
  KS=$($PY -c "import sys; sys.path.insert(0,'.'); from octo_corrector import load_o; print(load_o('$S/$F')[1]['ks'])")
  IN=$S/$F
  for KF in ${KFS:-13 21}; do
    O=$S/noise_z1/D${D}_kf$KF; mkdir -p $O
    $PY -u form_s.py jump $O --D $D --states_s $IN --deg 0 --held 1 --mob 8 --kfreeze $KF --ks $KS --kc 220 --delta fit --segs_from $IN \
      --tol 1e-58 --it_max 4 --own 1 --jac qq --res od --threads 4 --disc 0 --ham 0 --commit $(git rev-parse --short=8 HEAD) > $O/jump.log 2>&1
    echo "D $D kfreeze $KF rc $? $(date -u '+%H:%M:%S')"
    grep -E 'start: max|end state|converged|the full system' $O/jump.log | cut -c1-220
    IN=$(ls $O/jump_s_D*.npz) || break
  done
done
