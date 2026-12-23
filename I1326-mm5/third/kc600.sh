#!/bin/bash
# #1326: |F| of stored states at the same z with the centre series cut at KC terms instead of the state's 220, by form_s.py jump
# with no Newton step. ks is the state's, raised to 400 if shorter.
# kc600.sh KC D KFREEZE STATE [TAG]   (STATE is relative to this folder; writes kc_check/D<D><TAG>_kc<KC>/)
set -u
S=$(cd "$(dirname "$0")" && pwd); PY=/Users/nathan/Source/venv-1326t/bin/python
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Source/choptuik-1326t5/hp || exit 1
KC=$1 D=$2 KF=$3 F=$4 O=$S/kc_check/D$2${5:-}_kc$1; mkdir -p $O
KS=$($PY -c "import sys; sys.path.insert(0,'.'); from octo_corrector import load_o; print(max(400, load_o('$S/$F')[1]['ks']))")
nice -n 10 $PY -u form_s.py jump $O --D $D --states_s $S/$F --deg 0 --mob 8 --kfreeze $KF --ks $KS --kc $KC --delta fit --segs_from $S/$F \
  --tol 1e-75 --it_max 0 --own 1 --jac qq --res od --threads 2 --disc 0 --ham 0 --commit $(git rev-parse --short=8 HEAD) > $O/jump.log 2>&1
echo "D $D kf $KF kc $KC ks $KS $F: $(grep -oE 'start: max \|F\| [0-9.e+-]+' $O/jump.log || tail -n 1 $O/jump.log | cut -c1-200)"
