#!/bin/bash
# usage: rates_scan.sh STATE LAM  -- one real-axis determinant (second_low.py rates --lams=LAM), run from hp/
O=/home/nathan/Source/raw-1326n/I1326-dh610-count
n=$(basename $1 .npz); nice -n 19 python -u second_low.py rates $1 --kf=11 --lams=$2 > $O/logs/rates/${n}_$2.log 2>&1
echo "exit $?" >> $O/logs/rates/${n}_$2.log
