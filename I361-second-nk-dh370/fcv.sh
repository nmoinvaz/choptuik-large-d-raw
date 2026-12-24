#!/bin/bash
# usage: fcv.sh TAG args...   (forecast with a flat v, no profile)
cd /home/nathan/Source/out-361s2rev/p13; T=$1; shift 1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326m/bin/python /home/nathan/Source/choptuik-361s2rev/solver/inner_conv/second_forecast_361.py /home/nathan/Source/out-361s2rev/p7/centre_ns2.json "$@" > fc_$T.log 2>&1; echo "exit $?" >> fc_$T.log
