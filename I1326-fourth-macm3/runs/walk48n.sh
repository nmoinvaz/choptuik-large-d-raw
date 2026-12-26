#!/bin/sh
# walk48n.sh TO H THREADS [extra]: as walk48.sh, the first node at 0.1 (states from n10/ and top47n/), into top47n/
cd /Users/nathan/Source/out-1328s4 || exit 1
to=$1; h=$2; th=$3; shift 3
out=${OUT:-top47n}
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=$th
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/fourth_low_walk.py $out \
  --states="n10/D[23]*.npz,top47n/D[0-9]*.npz" --to=$to --h=$h --hmax=$h --hmin=0.25 --M=48 --kf=13 --top=47 --tail=5 \
  --ks=500 --kc=330 --deg=3 --floor=1e-3 --up=1 --down=1 --cap=7200 --threads=$th --tailmax=1e-3 --kscheck --allow_unraw "$@"
rc=$?
echo "walk48n $out to $to exit $rc $(date -u +%H:%M)"
