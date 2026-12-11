#!/bin/bash
# Builds the three Delta tables of today and the two table controls (mm5's build_table.py, unchanged).
source ~/venv/bin/activate
cd ~/w1201b
I=~/out1201b/inputs; T=~/out1201b/tables
mkdir -p $T
B=(python solver/lowd_law/build_table.py --sprite $I/I1200-sprite/results/delta_table.csv --series $I/I1067-dh610/series_D3.0475_M512_N12.npz --pred $I/I1153-mac/p3/pilot_predictions.csv)
for m in sprite added current; do
  nice -n 10 "${B[@]}" --mode $m --out $T/delta_table_$m.csv > $T/build_$m.log 2>&1
  echo "build_table --mode $m: exit $?: $(tail -1 $T/build_$m.log)"
done
cmp $T/delta_table_sprite.csv $I/I1200-sprite/results/delta_table.csv && echo "sprite mode: BYTE-IDENTICAL to the report's delta_table.csv (cmp exit $?)"
nice -n 10 "${B[@]}" --mode added --mutate series --out $T/delta_table_mut.csv > $T/build_mutate_series.log 2>&1
echo "build_table --mutate series: exit $? (must be nonzero): $(tail -1 $T/build_mutate_series.log)"
