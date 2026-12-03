#!/bin/bash
# ci_review.py and check_numbers.py --selftest at the committed head, after run_final.sh's build (row 5's Euler, A and Gauss's sum).
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
B=/Users/nathan/Source/choptuik-1135/lean/scratch1135/gauss/final
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD > $B/ci_head.txt
git status --short -- . ../proof >> $B/ci_head.txt
LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py > $B/ci_review.log 2>&1
echo "ci_review exit $?"
date -u '+%Y-%m-%d %H:%M ci_review done'
cd /Users/nathan/Source/choptuik-1135 || exit 1
nice -n 10 /Users/nathan/venv-314/bin/python check_numbers.py --selftest > $B/cn.log 2>&1
echo "cn exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
