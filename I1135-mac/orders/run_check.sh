#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/orders || exit 1
PY=/Users/nathan/venv-314/bin/python
for m in none e3 order phi wit; do
  t0=$(date +%s)
  if [ $m = none ]; then f=check_orders.log; a=""; else f=check_orders_$m.log; a="--mutate=$m"; fi
  nice -n 10 $PY check_orders.py $a --lean=/Users/nathan/Source/choptuik-1135/lean > $f 2>&1
  e=$?
  t1=$(date +%s)
  echo "$f exit $e $((t1 - t0)) s $(date -u '+%Y-%m-%d %H:%M')"
done
echo done
exit
}
