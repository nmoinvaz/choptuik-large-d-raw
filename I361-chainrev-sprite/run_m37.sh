#!/bin/sh
cd ~/w361chainrev/solver/inner_conv; R=$HOME/out361chainrev/run
nice -n 10 ~/venv/bin/python conv.py zero second 70 0.029529 3 --out=$R/START_second_3.npz > $R/conv3.log 2>&1
~/venv/bin/python $HOME/out361chainrev/scratch/peak.py nice -n 10 ~/venv/bin/python nk_point.py $R/START_second_3.npz inf 150 3 --Jc=200 --Mc=3 --cut=3 --M2=3 --chain=1 --rho=1/34 --goal=1e-28 --dN=180 --d1=70 --save=$R/c3.json > $R/close3.log 2> $R/close3.time; echo "M3 exit $?" >> $R/m37.txt
nice -n 10 ~/venv/bin/python conv.py zero second 70 0.0278889 5,7 --out=$R/START_second_7.npz > $R/conv7.log 2>&1
~/venv/bin/python $HOME/out361chainrev/scratch/peak.py nice -n 10 ~/venv/bin/python nk_point.py $R/START_second_7.npz inf 125 7 --Jc=175 --Mc=7 --cut=7 --M2=7 --chain=1 --rho=1/36 --goal=1e-28 --dN=160 --d1=70 --save=$R/c7.json > $R/close7.log 2> $R/close7.time; echo "M7 exit $?" >> $R/m37.txt
