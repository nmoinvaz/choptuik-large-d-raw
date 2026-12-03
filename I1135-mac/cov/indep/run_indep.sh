#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
D=scratch1135/cov/indep
date -u '+start %Y-%m-%d %H:%M'
for f in review/MustFail*.lean; do
  b=$(basename "$f" .lean)
  cat "$f" "$D/tail.lean" > "$D/$b.lean"
  LEAN_NUM_THREADS=2 nice -n 10 lake env lean "$D/$b.lean" > "$D/$b.out" 2>&1
  echo "$b exit $? decls $(grep -c '^DECL ' "$D/$b.out")"
done
date -u '+end %Y-%m-%d %H:%M'
exit
}
