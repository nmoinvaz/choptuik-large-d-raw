#!/bin/sh
# rtwalk4.sh D [THREADS] [CUTS] : the RT start at D, extrapolated by 1/D from the last $O (4) RT states listed in rt/walk.txt (rtshoot predict),
# then rtshoot's cut Newton in double-double (rt/D<D>.log, rt/D<D>.rts, the state after each stage in rt/D<D>_s.rts)
cd /Users/nathan/Source/out-1328s4 || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=${2:-3}
./rtshoot-n predict rt/D$1_p.rts $(tail -n ${O:-4} rt/walk.txt) --to=$1 --by=1/D || exit 1
nice -n 12 caffeinate -is ./rtshoot-n newton rt/D$1_p.rts rt/D$1.rts --prec=d --weak=${W:-140} --iter=20 --cut=${3:-1e-2,1e-4,1e-6} --stage=rt/D$1_s.rts > rt/D$1.log 2>&1
echo "D $1 rt exit $? $(date -u +%H:%M)"
