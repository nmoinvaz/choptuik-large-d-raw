#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean
LEAN_NUM_THREADS=2 nice -n 10 lake build DSS > scratch1135/rj/build.log 2>&1; echo "exit $?" >> scratch1135/rj/build.log
LEAN_NUM_THREADS=1 nice -n 10 lake env lean review/Axioms1135w.lean > scratch1135/rj/axioms.log 2>&1; echo "exit $?" >> scratch1135/rj/axioms.log
LEAN_NUM_THREADS=1 nice -n 10 lake env lean review/MustFail1135w.lean > scratch1135/rj/mustfail.log 2>&1; echo "exit $?" >> scratch1135/rj/mustfail.log
echo done
exit
}
