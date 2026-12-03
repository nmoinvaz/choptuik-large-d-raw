#!/bin/bash
# #1107 amendment 13, B: the homotopy in x_m2 from fix1_0004 (n = -72.3), c0 block's Jacobian step 1e-11, 2 processes
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
git log --oneline -1 > $O/code13b.txt
nice -n 10 $PY negn_qd.py homotopy $O/hom72 --state $S/neg16j11/pts/fix1_0004_z0.npz --ks 320 --series $O/real_D16x.json \
  --procs 2 --jstep_c0 1e-11 --tag hom72 > $O/hom72.log 2>&1
echo "hom72 exit $? $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt
exit
}
