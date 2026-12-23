#!/bin/zsh
cd ~/w366t/solver/proof
O=$HOME/out366t
for m in "$@"; do
  nice -n 10 ~/venv/bin/python b5_labelflow.py --ustar=0.00850084 --z1=0.002 --mutate=$m > $O/ctl_label_$m.log 2>&1; echo "exit $?" >> $O/ctl_label_$m.log
done
