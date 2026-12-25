#!/bin/zsh
cd ~/w361box49rev/solver/inner_conv
R=~/raw361box49/I361-box-lower2-macm3
for rd in 1/8000 1/7000 1/6800 1/6600 1/6400; do
  OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python nk_box_49_lemma1.py interval 4 --cut=5 --J=66 --Jw=160 --L=151 --ratio=11/10 --rdisc=$rd --pd=11 --centre=$R/centre_r5.json.gz --out=$HOME/out361box49rev/lem1/none > $HOME/out361box49rev/lem1/rd_${rd/\//-}.log 2>&1
  echo "rdisc $rd exit $? : $(grep -E 'disc:|does not' $HOME/out361box49rev/lem1/rd_${rd/\//-}.log | tail -1 | cut -c1-120)" >> $HOME/out361box49rev/lem1/summary.log
done
