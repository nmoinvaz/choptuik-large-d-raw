#!/bin/sh
# rechecks on the final code: the documented polish, the probe's controls through the CLI, the first solution, the old path
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
say() { echo "$(date -u '+%H:%M:%S UTC') $*"; }
nice -n 10 $PY second_361_run.py polish $OUT/centre48_ns.json $OUT/centre48_doc.json > $OUT/polish_doc.log 2>&1; say "polish exit $?"
S="verify $OUT/centre48_doc.json --blk=30,21,20 --kappa=5,4,16 --Jw=130 --Mw=300 --probe=8 --dd"
for m in none pbound prow; do
  a=""; [ $m = none ] || a="--mutate=$m"
  nice -n 10 $PY second_361_run.py $S $a > $OUT/doc_1334_$m.log 2>&1; say "small block $m exit $?"
done
nice -n 10 /usr/bin/time -l $PY nk_second.py verify --centre $OUT/centre_361.json --probe 8 --dd --out $OUT/first_dd.json > $OUT/first_dd.log 2>&1; say "first dd exit $?"
for d in $OUT/base $W; do
  n=new; [ $d = $W ] || n=base
  (cd $d && nice -n 10 $PY second_361_run.py verify $OUT/centre48_ns.json --blk=30,21,20 --kappa=5,4,16 --Jw=130 --Mw=300 --probe=8 > $OUT/old_$n.log 2>&1; say "old $n exit $?")
done
cmp $OUT/old_base.log $OUT/old_new.log; say "old path cmp exit $?"
