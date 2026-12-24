#!/bin/bash
cd ~/w361modes2
export OPENBLAS_NUM_THREADS=4
for jm in "20 11" "40 21" "60 31" "80 41"; do set -- $jm
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python solver/inner_conv/mode_second.py ~/out361modes2/data/inf130.json spectrum --J=$1 --M=$2 --out=$HOME/out361modes2/res $( [ $1 -le 40 ] && echo --vec=1 ) ) > ~/out361modes2/res/spectrum_$1_$2.log 2>&1
  echo "J=$1 M=$2 exit $?" >> ~/out361modes2/res/spectrum_exits.txt
done
