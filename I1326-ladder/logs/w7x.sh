#!/bin/zsh
# TAG STATES DS KFS EXTRA...: walk of the fifth solution
cd ~/Source/choptuik-1326c61/hp; export OPENBLAS_NUM_THREADS=2; O=~/Source/out-1326c; g=$1 s=$2 d=$3 k=$4; shift 4
exec nice -n 10 ~/Source/venv-1326t/bin/python -u ladder_reduce.py walk $O/seventh_walk --states=$s --D=$d --kf=$k --threads=5 "$@" > $O/w7w_$g.log 2>&1
