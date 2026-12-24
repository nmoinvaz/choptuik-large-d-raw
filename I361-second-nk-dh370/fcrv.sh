#!/bin/bash
# usage: fcrv.sh TAG R VFILE args...   (forecast on the centre rescaled to rho 1/R with a v profile)
cd /home/nathan/Source/out-361s2rev/p13; T=$1; R=$2; V=$3; shift 3
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326m/bin/python /home/nathan/Source/choptuik-361s2rev/solver/inner_conv/second_forecast_361.py /home/nathan/Source/out-361s2rev/p13/centre_rho$R.json --vfile=$V "$@" > fc_$T.log 2>&1; echo "exit $?" >> fc_$T.log
