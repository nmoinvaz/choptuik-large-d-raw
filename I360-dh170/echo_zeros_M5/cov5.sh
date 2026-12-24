#!/bin/bash
# cov5.sh CMD [more args] : H2 covering command at M = 5 (centre39.txt), run directory $OUT/cov/s2
source /home/nathan/Source/out-360s5/env.sh
CMD=$1; shift
P=$(cat $OUT/centre39.txt)
D=$OUT/cov/${COVD:-s2}; mkdir -p $D
exec $PY lemma6b1_cover_M5_discs.py $CMD --M=5 --x=$P --h=${COVH:-1e-12} --tag=_s2 --runsdir=$D "$@"
