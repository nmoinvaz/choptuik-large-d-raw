#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
L=scratch1135/orders
for f in Axioms1135zr MustFail1135zr MustFail1135zs; do
  t0=$(date +%s)
  nice -n 10 lake env lean review/$f.lean > $L/$f.log 2>&1
  e=$?
  t1=$(date +%s)
  echo "$f exit $e $((t1 - t0)) s $(date -u '+%Y-%m-%d %H:%M')"
done
echo done
exit
}
