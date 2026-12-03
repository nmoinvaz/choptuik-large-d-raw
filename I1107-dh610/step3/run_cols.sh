#!/bin/bash
# #1107 amendment 12: single Jacobian columns at the two C5 starts (negn_qd.py cols); argument: a label (old, new)
{
cd /home/nathan/Source/choptuik-1107-qd/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd/cols
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
L=$1
mkdir -p $O || exit 1
nice -n 10 $PY negn_qd.py cols --state $S/neg16j11/pts/fix1_0004_z0.npz > $O/cols_n72_$L.txt 2>$O/cols_n72_$L.err &
nice -n 10 $PY negn_qd.py cols --state $S/fix320/pts/fix3_0001_z0.npz > $O/cols_n56_$L.txt 2>$O/cols_n56_$L.err &
wait
exit
}
