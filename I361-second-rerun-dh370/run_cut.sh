#!/bin/bash
# usage: run_cut.sh LOG [extra nk_point options]   (merged nk_point.py of wip/i361-convergent e7b03a507, 4 threads)
cd /home/nathan/Source/choptuik-361s2cut/solver/inner_conv; L=$1; shift
export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4
/usr/bin/time -v nice -n 10 /home/nathan/Source/venv-1326m/bin/python nk_point.py /home/nathan/Source/out-361nk/s2/centre_36_big.json inf 90 41 --Jc=130 --Mc=121 --rho=1/36 --M2=161 --dN=80 --dL=130 "$@" > $L 2>&1
echo "exit $?" >> $L
