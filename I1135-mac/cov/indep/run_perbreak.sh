#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
D=scratch1135/cov/indep
for f in review/MustFail*.lean; do
  b=$(basename "$f" .lean)
  s=${b#MustFail1135}
  out=$(python3 "$D/perbreak_cov.py" "$s" "$D/$b.out" "$D/$b.lean" 2>&1)
  rc=$?
  echo "$b exit $rc: ${out##*$'\n'}"
done
exit
}
