#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean
D=scratch1135/head/review
echo "$(date -u '+%Y-%m-%d %H:%M') start $(git rev-parse HEAD)" > $D/run_dev.log
one() {
  f=$1
  s=$(date +%s)
  LEAN_NUM_THREADS=2 timeout 3000 nice -n 10 lake env lean $D/dev_$f.lean > $D/dev_$f.log 2>&1
  e=$?
  echo "$f exit $e $(( $(date +%s) - s )) s errors $(grep -c ': error' $D/dev_$f.log)" >> $D/run_dev.log
}
export -f one; export D
printf '%s\n' MustFail1135zy Axioms1135zv MustFail1135zw MustFail1135zx MustFail1135zz MustFail1135zv | xargs -P 2 -I{} bash -c 'one {}'
echo "$(date -u '+%Y-%m-%d %H:%M') done" >> $D/run_dev.log
exit
}
