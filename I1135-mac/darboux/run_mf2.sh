#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
L=scratch1135/darboux
export LEAN_NUM_THREADS=2
for f in MustFail1135zp MustFail1135zq; do
  nice -n 10 lake env lean review/$f.lean > $L/$f.log 2>&1; echo "$f exit $?" >> $L/run_mf2.log
  python3 $L/perbreak.py ${f#MustFail1135} $L/$f.log >> $L/run_mf2.log 2>&1; echo "perbreak $f exit $?" >> $L/run_mf2.log
done
echo done >> $L/run_mf2.log
exit
}
