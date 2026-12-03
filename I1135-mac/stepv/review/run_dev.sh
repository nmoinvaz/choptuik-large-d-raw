#!/bin/bash
# The dev review files of Proposition4Product, two Lean processes at a time, from lean/.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
D=scratch1135/stepv/review
one() {
  f=$1
  date -u "+%Y-%m-%d %H:%M:%S start $f"
  LEAN_NUM_THREADS=2 nice -n 10 timeout 1800 lake env lean $D/$f.lean > $D/$f.log 2>&1
  e=$?
  echo "$f exit $e errors $(grep -c ': error' $D/$f.log)"
}
one dev_Axioms1135pa
one dev_MustFail1135pa &
one dev_MustFail1135pb
wait
one dev_MustFail1135pc
date -u '+%Y-%m-%d %H:%M:%S done'
exit
}
