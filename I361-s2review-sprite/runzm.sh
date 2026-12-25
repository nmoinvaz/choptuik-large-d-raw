#!/bin/zsh
cd ~/w361ms2rev
rm -f /home/sprite/out361ms2rev/logs/zeros_mut_exits.txt
for m in none omega scale drop rho; do
  a=""; [ "$m" != none ] && a="--mutate=$m"
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python solver/inner_conv/mode_s2_check.py /home/sprite/out361ms2rev/raw/rawc/I361-modes/center/inf130.json zeros --J=30 --M=21 --prec=320 --fc=120 --start=0.0001,1.0001,2.0001 --expect=0,1,2 --tol=1e-6 $a > /home/sprite/out361ms2rev/logs/zeros_mut_$m.log 2>&1; echo "mutate=$m exit $?" >> /home/sprite/out361ms2rev/logs/zeros_mut_exits.txt )
done
