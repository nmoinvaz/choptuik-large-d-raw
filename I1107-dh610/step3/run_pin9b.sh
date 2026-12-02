#!/bin/bash
# #1107 amendment 4: the jP 9 pinned march a third time, after run_pin9.sh's chord could not take a step from the
# march's last state (max|F| 0.028 at three Jacobians); the chord's step is halved from 9f1092b7 on
{
cd /home/nathan/Source/choptuik-1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
mv $O/pin16j9.log $O/pin16j9.second.log
mv $O/pin16j9/pin.jsonl $O/pin16j9/pin.second.jsonl
git log --oneline -1 > $O/code9b.txt
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j9 --series $SER --src fix1 --e0 -0.013835542440660474 \
  --e_stop -0.045 --de 2.5e-3 --procs 2 --tag pin > $O/pin16j9.log 2>&1
echo "exit pin16j9 (third) $?" >> $O/checks.log
exit
}
