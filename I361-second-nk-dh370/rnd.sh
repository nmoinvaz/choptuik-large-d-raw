#!/bin/bash
# usage: rnd.sh R BLK  (nk_second verify at rho 1/R on the rescaled centre, kappa 5,4,16 Jw 130 Mw 1000; log p15/rnd_R_BLK.log)
cd /home/nathan/Source/choptuik-361s2rev/solver/inner_conv; O=/home/nathan/Source/out-361s2rev
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
C=$O/p13/centre_rho$1.json; [ $1 = 36 ] && C=$O/p7/centre_ns2.json
nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326m/bin/python second_361_run.py verify $C --blk=$2 --kappa=5,4,16 --Jw=130 --Mw=1000 > $O/p15/rnd_$1_${2//,/_}.log 2>&1; echo "exit $?" >> $O/p15/rnd_$1_${2//,/_}.log
