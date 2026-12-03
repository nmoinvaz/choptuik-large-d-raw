#!/bin/bash
# #1107 amendment 10: the family test at ks 320 (re-evaluated at ks 380) at jP 11's free state at n = -72.3
{
cd /home/nathan/Source/choptuik-1107-frat || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step3/fam
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
git log --oneline -1 > $O/code.txt
nice -n 10 $PY $O/weakprobe4.py $O $O/pts/fix1_0004_z0.npz 320 > $O/fam_ks320.log 2>&1
echo "exit $?" >> $O/fam_ks320.log
exit
}
