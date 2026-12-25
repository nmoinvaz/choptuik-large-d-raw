#!/bin/sh
# the first solution: centre, then verify without and with --dd, at section 9's setting
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
nice -n 10 $PY nk_second.py centre --start $OUT/start_first.csv --out $OUT/centre_361.json > $OUT/first_centre.log 2>&1
echo "centre exit $?"
for m in f64 dd; do
  a=""; [ $m = dd ] && a="--dd"
  nice -n 10 /usr/bin/time -l $PY nk_second.py verify --centre $OUT/centre_361.json --probe 8 $a --out $OUT/first_$m.json > $OUT/first_$m.log 2>&1
  echo "verify $m exit $?"
done
