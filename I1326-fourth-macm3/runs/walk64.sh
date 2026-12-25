#!/bin/sh
# walk64.sh TO [--mutate=...] : Gundlach's form on 64 points, last node 0.8, from seed64/ down to D TO, into top63/
cd /Users/nathan/Source/out-1328s4 || exit 1
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=5
TO=$1; shift
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/fourth_low_walk.py top63 --states='seed64/D*.npz' --to=$TO --h=2 --hmax=2 --hmin=0.25 --M=64 --kf=13 --top=63 --tail=5 --ks=500 --kc=330 --deg=3 --floor=1e-5 --up=3e-7 --down=3e-6 --cap=7200 --threads=5 --tailmax=1e-5 --kscheck --allow_unraw "$@"
echo "walk to $TO exit $? $(date -u +%H:%M)"
