#!/bin/bash
# #1107 amendment 12: the second points of C3 (D 100) and C5 (n = -72.3), on the 2 threads freed by stopping (a);
# then the truncation checks of (a)'s last accepted point. Exit codes go to checks.txt.
{
cd /home/nathan/Source/choptuik-1107-qd/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
X="nice -n 10 $PY negn_qd.py"
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
cd $S/fix320 && nice -n 10 $PY $S/pin/tails.py $S/fix320 fix1,fix3 > tails.txt 2>&1
nice -n 10 $PY $S/pin/ksdep.py $S/fix320 $S/fix320/pts/fix3_0001_z0.npz 320,380 > ksdep.txt 2>&1
cd /home/nathan/Source/choptuik-1107-qd/hp/i1107 || exit 1
$X solve $O/c3b --state /home/nathan/Source/raw-i1107/I1107-dh610/step2/hp16j11/pts/hp_102041_z0.npz --ks 200 \
  --xm2 0.6875 --nin 0 --nout 12 --ref state --dbar 1e-18 --procs 2 --tag c3_D100 > $O/c3_D100.log 2>&1
rec c3_D100 $?
$X solve $O/c5b --state $S/neg16j11/pts/fix1_0004_z0.npz --ks 320 --series $O/real_D16x.json --dbar 1e-8 --procs 2 \
  --tag c5_n72 > $O/c5_n72.log 2>&1
rec c5_n72 $?
exit
}
