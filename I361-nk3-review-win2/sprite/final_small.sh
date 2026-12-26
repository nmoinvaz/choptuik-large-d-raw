#!/bin/bash
cd ~/wthirdrev/solver/inner_conv
PY=$HOME/venv/bin/python; C=$HOME/in361third/third_56.json; F=$HOME/outthirdrev/final; K=$HOME/outthirdrev/prog/keep_small
( ulimit -v 3500000; nice -n 10 $PY -I third_review_block.py $C --blk=20,21,20 --akeep=$K --block=$K/block.npz --cols=60 --both --seed=7 --out=$HOME/outthirdrev/blk_small60.json > $F/block_small60.log 2>&1; echo "exit $?" >> $F/block_small60.log )
( ulimit -v 3500000; nice -n 10 $PY -I third_review.py columns $C $HOME/outthirdrev/prog --which=small --first=1 --mutate=bound > $F/columns_bound.log 2>&1; echo "exit $?" >> $F/columns_bound.log )
