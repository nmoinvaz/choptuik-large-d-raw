#!/bin/bash
# Final review runs, then ci_review.py and check_numbers.py --selftest, one Lean process at a time.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
B=scratch1135/binet/final
timeout 5400 bash $B/run_final.sh > $B/run_final.log 2>&1
echo "run_final exit $?"
date -u '+%Y-%m-%d %H:%M ci_review start'
git rev-parse HEAD
nice -n 10 timeout 7200 /Users/nathan/venv-314/bin/python review/ci_review.py > $B/ci_review.log 2>&1
echo "ci_review exit $?"
cd /Users/nathan/Source/choptuik-1135 || exit 1
date -u '+%Y-%m-%d %H:%M check_numbers start'
nice -n 10 timeout 3600 /Users/nathan/venv-314/bin/python check_numbers.py --selftest > lean/$B/check_numbers.log 2>&1
echo "check_numbers exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
