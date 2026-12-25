#!/bin/zsh
cd ~/w361ms2rev
for m in none line claim swap drop; do
  a=""; [ "$m" != none ] && a="--mutate=$m"
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python solver/inner_conv/mode_s2_check.py /home/sprite/out361ms2rev/raw/rawc/I361-modes/center/inf130.json count --J=30 --M=21 --prec=320 --fc=120 --re=3 --gl=8 --procs=2 --claim=3 --polish=0 $a > /home/sprite/out361ms2rev/logs/count_mut_$m.log 2>&1; echo "mutate=$m exit $?" >> /home/sprite/out361ms2rev/logs/count_mut_exits.txt )
done
