#!/bin/sh
# block --dd at n = 1334 with its mutations, then the old path against the base commit's files
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
for m in none dfent norefine noterm; do
  a=""; [ $m = none ] || a="--mutate=$m"
  nice -n 10 $PY nk_second.py block --centre $OUT/centre48_ns.json --blk=30,21,20 $a --out $OUT/block_1334_$m.json > $OUT/block_1334_$m.log 2>&1
  echo "block 1334 $m exit $?"
done
for d in $OUT/base $W; do
  n=new; [ $d = $W ] || n=base
  (cd $d && nice -n 10 $PY second_361_run.py verify $OUT/centre48_ns.json --blk=30,21,20 --kappa=5,4,16 --Jw=130 --Mw=300 --probe=8 > $OUT/old_$n.log 2>&1; echo "old $n exit $?")
done
cmp $OUT/old_base.log $OUT/old_new.log; echo "old path cmp exit $?"
nice -n 10 $PY second_361_run.py verify $OUT/centre48_ns.json --blk=30,21,20 --kappa=5,4,16 --Jw=130 --Mw=300 --probe=8 --dd > $OUT/dd_verify_1334.log 2>&1
echo "verify dd 1334 exit $?"
