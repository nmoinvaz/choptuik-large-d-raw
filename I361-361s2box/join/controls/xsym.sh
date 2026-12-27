#!/bin/bash
# is the stored inverse equal to its reflection to the bit; the planted fault must exit 1
cd $HOME/Source/out-361s2box/join/inner_conv; P=$HOME/Source/venv-1326n/bin/python; R=$HOME/Source/out-361s2box/joinctl; export PYTHONPATH=$PWD
for m in none asym; do a=""; [ $m = none ] || a="--mutate=$m"; nice -n 10 $P $R/box_code_review.py xsym $HOME/Source/out-361s2box/box10002 90 41 $a > $R/xsym_$m.log 2>&1; echo "xsym $m rc $?" >> $R/xsym.rc; done
echo end >> $R/xsym.rc
