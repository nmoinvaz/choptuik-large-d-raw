#!/bin/bash
# centres of the M-systems saved for the comparison with Theorem A's (A, B, C)
cd ~/w361cutrev/solver/inner_conv
while pgrep -f queue2.sh > /dev/null; do sleep 10; done
mkdir -p ~/out361cutrev/centres
for M in 1 3 5 7; do
  ( ulimit -v 3000000; nice -n 10 ~/venv/bin/python nk_point.py ~/out361cutrev/in/START_M$M.npz inf 60 $M --Jc=130 --Mc=$M --cut=$M --M2=$M --rho=41/1024 --goal=1e-30 --dN=70 --centre=1 --save=$HOME/out361cutrev/centres/centre_M$M.json > ~/out361cutrev/logs/centre_M$M.log 2>&1 )
done
cd ~/out361cutrev; M2=29 TAG=_m29 ./runcut.sh 13 13 --goal=1e-30 --dN=70
