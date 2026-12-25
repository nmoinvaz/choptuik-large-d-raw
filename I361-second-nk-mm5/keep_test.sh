#!/bin/sh
# at n = 1334: a run that keeps its inverse, a run that reads it back, and the three controls
. /Users/nathan/Source/out-361nk2/env.sh
cd $W
export MallocLargeCache=0
b="nk_second.py block --centre $OUT/centre48_ns.json --blk=30,21,20"
rm -rf "/Users/nathan/Source/out-361nk2/keep_test"
for run in keep read; do
  nice -n 10 $PY - <<PYEOF > $OUT/keep_$run.log 2>&1
import sys; sys.path.insert(0, "$W")
import nk_second as ns
ns.RHO = (1, 48); cen = ns.load_centre("$OUT/centre48_ns.json")
b = ns.Bounds(cen, 30, 21, 20, 5.0, 130, 300, kout=4.0, kfar=16.0, dd=True, keep="$OUT/keep_test")
ok, rec = ns.check_dd(b)
print(f"rounding {rec['rounding']:.3e}, R as used {rec['Rmax']:.3e}, check {ok}")
sys.exit(0 if ok and rec["rounding"] < 0.01 else 1)
PYEOF
  echo "$run exit $?"
done
for m in dfent norefine noterm; do
  nice -n 10 $PY $b --mutate=$m > $OUT/mut_$m.log 2>&1
  echo "mutate $m exit $?"
done
nice -n 10 $PY $b > $OUT/block_1334_final.log 2>&1
echo "block exit $?"
