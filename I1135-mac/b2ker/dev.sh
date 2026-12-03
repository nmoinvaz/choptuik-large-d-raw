#!/bin/bash
# Compile development copies of the review files against the module olean only.
cd /Users/nathan/Source/choptuik-1135/lean
for f in Axioms1135zt MustFail1135zt MustFail1135zu; do
  sed 's/^import DSS$/import DSS.FastEigenvaluesMRealKer/' review/$f.lean > scratch1135/b2ker/dev_$f.lean
  LEAN_NUM_THREADS=2 nice -n 10 lake env lean scratch1135/b2ker/dev_$f.lean > scratch1135/b2ker/dev_$f.log 2>&1
  echo "$f exit $?" >> scratch1135/b2ker/dev.log
done
echo done >> scratch1135/b2ker/dev.log
