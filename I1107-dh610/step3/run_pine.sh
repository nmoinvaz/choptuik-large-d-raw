#!/bin/bash
# #1107 amendment 8: jP 11's pinned march on from its first visible point (pinc_0004, n = -39.76) with a free chord at
# each visible point (--free_try), from step 0 (--pin0 re-solves pinc_0004 and tries the free chord there first)
{
cd /home/nathan/Source/choptuik-1107-free || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
git log --oneline -1 > $O/code_e.txt
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --series $SER --src pinc --e0 -0.02515359168241966 --pin0 --free_try \
  --e_stop -0.045 --de 2.5e-3 --tau 4e-6 --tau_f 1e-14 --free_acc 1e-20 --procs 2 --tag pine > $O/pin16j11e.log 2>&1
echo "exit $?" >> $O/pin16j11e.log
exit
}
