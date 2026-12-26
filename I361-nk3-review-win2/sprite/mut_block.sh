#!/bin/bash
cd ~/wthirdrev/solver/inner_conv
for m in order A weight drop; do
  ( ulimit -v 3500000; nice -n 10 ~/venv/bin/python -I third_review_block.py ~/in361third/third_56.json --blk=20,21,20 --akeep=$HOME/outthirdrev/prog/keep_small --block=$HOME/outthirdrev/prog/keep_small/block.npz --cols=12 --mutate=$m --out=/dev/null > ~/outthirdrev/blk_mut_$m.log 2>&1; echo "mutate=$m exit $?" >> ~/outthirdrev/blk_mut.rc )
done
