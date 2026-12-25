#!/bin/sh
# walk48.sh OUT TO H THREADS [extra]: Gundlach's form on 48 points, last node 0.8, from the states at D 28 up down to D TO, into OUT/
cd /Users/nathan/Source/out-1328s4 || exit 1
out=$1; to=$2; h=$3; th=$4; shift 4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=$th
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/fourth_low_walk.py $out \
  --states="seed64/D3[025].npz,top63/D28.npz,$out/D[0-9]*.npz" --to=$to --h=$h --hmax=$h --hmin=0.25 --M=48 --kf=13 --top=47 --tail=5 \
  --ks=500 --kc=330 --deg=3 --floor=1e-3 --up=1 --down=1 --cap=7200 --threads=$th --tailmax=1e-3 --kscheck --allow_unraw "$@"
echo "walk48 $out to $to exit $? $(date -u +%H:%M)"
