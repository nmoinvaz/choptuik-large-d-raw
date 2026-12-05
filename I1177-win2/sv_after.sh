#!/bin/bash
# wait for D's solve to end with rc 0 (job.log), then run its sv.py at kfreeze 3 with 3 threads; do nothing if the solve ends otherwise
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=$1
L=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun/D$D/job.log
until grep -q "^job rc" $L 2>/dev/null; do sleep 30; done
grep -q "^job rc 0" $L || { echo "D $D: the solve did not end with rc 0, sv.py not started" >> /c/Users/nathan/Source/i1177-run/sv_after.log; exit 3; }
echo "$(date -u +%H:%M:%S) D $D: solve rc 0, sv.py started" >> /c/Users/nathan/Source/i1177-run/sv_after.log
bash /c/Users/nathan/Source/i1177-run/run_sv_win2.sh $D 3
exit
}
