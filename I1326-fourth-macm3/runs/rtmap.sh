#!/bin/sh
# rtmap.sh D [THREADS] [SRC] [N, harmonics the map keeps] : the 48-point Gundlach state SRC/D<D>.npz (SRC lift48 or top33) mapped to RT at M 48 (rt/m<tag>.rts),
# then rtshoot's cut Newton in double-double (rt/D<tag>.rts); tag is D, with _<SRC> for any SRC but lift48
cd /Users/nathan/Source/out-1328s4 || exit 1
export PYTHONPATH=$PWD/rtbuild/solver/rt:/Users/nathan/Source/choptuik-1328s4/hp OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=${2:-2}
PY=/Users/nathan/Source/venv-1328s4/bin/python
src=${3:-lift48}; t=$1; [ "$src" = lift48 ] || t=$1_$src; keep=${4:+--cut=$4}
mkdir -p rt
$PY -u from_s3/second_low.py convert $src/D$1.npz rt/A$t.npz && $PY -u from_s3/rt_shoot_map.py rt/A$t.npz rt/m$t.rts --M=48 $keep &&
    nice -n 12 caffeinate -is ./rtshoot-n newton rt/m$t.rts rt/D$t.rts --prec=d --weak=140 --iter=12 --cut=1e-2,1e-4,1e-6 --stage=rt/D${t}_s.rts
echo "D $1 rt exit $? $(date -u +%H:%M)"
