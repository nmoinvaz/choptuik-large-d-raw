#!/bin/bash
# run_count.sh LABEL K SOLJSON RES BITS CONTOUR
source VENV/bin/activate
export FCS_RAW=RAW FCS_PREC=$5
cd CHECKOUT/solver/matter
out=SPRITE_OUT/counts/parts/$1_k$2_$4_$6.csv
log=SPRITE_OUT/counts/logs/$1_k$2_$4_$6.log
nice -n 10 python3 -u fluid_css_counts_run.py $1 $2 $3 $4 $out --only=$6 > $log 2>&1
echo "exit $? $1 $2 $4 $6" >> SPRITE_OUT/counts/logs/exit_codes.txt
