#!/bin/sh
# block --dd at n = 3844 and 5734, with peak memory and time
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
for c in 3844:60,31,30 5734:90,31,30; do
  n=${c%:*}; b=${c#*:}
  uptime > $OUT/block_$n.log
  nice -n 10 /usr/bin/time -l $PY nk_second.py block --centre $OUT/centre48_ns.json --blk=$b --out $OUT/block_$n.json >> $OUT/block_$n.log 2>&1
  echo "block $n exit $?"
  uptime >> $OUT/block_$n.log
done
