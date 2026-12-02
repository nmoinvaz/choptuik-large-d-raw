#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
date -u '+%Y-%m-%d %H:%M start'
LEAN_NUM_THREADS=2 nice -n 10 lake build DSS > /Users/nathan/Source/choptuik-1135/lean/scratch1135/darboux/build.log 2>&1
echo "build exit $?"
date -u '+%Y-%m-%d %H:%M build done'
LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py > /Users/nathan/Source/choptuik-1135/lean/scratch1135/darboux/ci_review.log 2>&1
echo "ci_review exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
