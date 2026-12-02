#!/bin/bash
# #1107: jP 9 again, from the series' member of the family: --pin0 at n = -72.3 (start_0004), steps of 1.25e-3, tau 4e-6.
# Code d66af3bd from the worktree choptuik-1107-pin0, so the jP 11 march of run_pin3.sh keeps its checkout
{
cd /home/nathan/Source/choptuik-1107-pin0 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
git log --oneline -1 > $O/code9d.txt
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j9 --series $SER --src start --e0 -0.013835542440660474 --pin0 \
  --e_stop -0.045 --de 1.25e-3 --tau 4e-6 --procs 2 --tag pind > $O/pin16j9d.log 2>&1
echo "exit $?" >> $O/pin16j9d.log
exit
}
