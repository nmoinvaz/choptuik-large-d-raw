#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
L=scratch1135/darboux
export LEAN_NUM_THREADS=2
nice -n 10 lake build DSS > $L/build_dss.log 2>&1; echo "build DSS exit $?" >> $L/run_review.log
for f in Axioms1135zp MustFail1135zp MustFail1135zq; do
  /usr/bin/time -p nice -n 10 lake env lean review/$f.lean > $L/$f.log 2> $L/$f.time; echo "$f exit $?" >> $L/run_review.log
done
echo done >> $L/run_review.log
exit
}
