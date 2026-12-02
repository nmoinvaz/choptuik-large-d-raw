#!/bin/bash
# lake build DSS, then ci_review.py, from lean/ (LEAN_NUM_THREADS=2, nice 10); logs in this folder.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
D=scratch1135/route3d
git rev-parse --short HEAD > $D/ci_head.txt
date -u '+build start %Y-%m-%d %H:%M:%S'
nice -n 10 lake build DSS > $D/build_ci.log 2>&1
echo "build exit $?"
date -u '+ci start %Y-%m-%d %H:%M:%S'
t0=$(date +%s)
nice -n 10 python3 review/ci_review.py > $D/ci.log 2>&1
e=$?
echo $(( $(date +%s) - t0 )) > $D/ci.time
echo "ci exit $e"
date -u '+end %Y-%m-%d %H:%M:%S'
exit
}
