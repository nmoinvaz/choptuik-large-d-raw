#!/bin/bash
# item 3: the h = 1e-9 box about refine_M3_a at main, to test that the centre letter is the cause
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
B=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/sc/boxa
cd $HOME/Source/choptuik-1158b7/solver/proof || exit 9
t0=$(date +%s)
nice -n 10 $PY certify_M.py box 3 --centre=data/A_M_refine_M3_a.json --use_out --h=1e-9 --w=1e-16 \
   --out=$B/A_M_box_M3_1e-9.json --log=$B/A_M_box_M3_1e-9.log > $B/box.out 2>&1
echo "exit $?" >> $B/box.out
echo "seconds=$(( $(date +%s)-t0 ))" > $B/done
