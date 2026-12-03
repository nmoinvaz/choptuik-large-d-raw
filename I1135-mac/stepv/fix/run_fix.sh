#!/bin/bash
# product_bound's break: rebuild, regenerate Axioms1135t and MustFail1135t, run them, axcheck and perbreak, from lean/.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
B=scratch1135/stepv/fix
PY=/Users/nathan/venv-314/bin/python
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD
nice -n 10 timeout 3600 lake build DSS > $B/build.log 2>&1
echo "build exit $?"
$PY scratch1135/r8/mkaxioms1135t.py
echo "mkaxioms exit $?"
$PY scratch1135/r8/mkmustfail1135t.py 0
echo "mkmustfail (count 0) exit $?"
s=$(date +%s)
nice -n 10 timeout 1800 lake env lean review/Axioms1135t.lean > $B/Axioms1135t.log 2>&1
echo "Axioms1135t exit $? $(( $(date +%s) - s )) s errors $(grep -c ': error' $B/Axioms1135t.log)"
s=$(date +%s)
nice -n 10 timeout 1800 lake env lean review/MustFail1135t.lean > $B/MustFail1135t.log 2>&1
echo "MustFail1135t exit $? $(( $(date +%s) - s )) s errors $(grep -c ': error' $B/MustFail1135t.log)"
$PY $B/../final/axcheck.py review/Axioms1135t.lean $B/Axioms1135t.log > $B/axcheck.log 2>&1
echo "axcheck exit $?"
$PY $B/../final/perbreak_zv.py t $B/MustFail1135t.log > $B/perbreak_t.log 2>&1
echo "perbreak_t exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
