#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
R=scratch1135/binet/review
for f in Axioms1135bi MustFail1135bi MustFail1135bj MustFail1135bk; do
  t0=$(date +%s)
  nice -n 10 timeout 1800 lake env lean $R/dev_$f.lean > $R/dev_$f.log 2>&1
  e=$?
  echo "$f exit $e $(( $(date +%s) - t0 )) s errors $(grep -c ': error' $R/dev_$f.log)"
done
echo done
exit
}
