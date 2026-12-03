#!/bin/bash
# #1107 amendment 9: free chords at e = -0.045, -0.040, -0.035, -0.030 from jP 11's pinned states (pinc, linear
# prediction from n = -41.8 and -39.8) with Delta = series, up to 13 Jacobians each
{
cd /home/nathan/Source/choptuik-1107-frat || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
git log --oneline -1 > $O/code_frat.txt
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --series $SER --src pinc --e0 -0.02515359168241966 --e_stop -0.065 \
  --free_at -0.045,-0.040,-0.035,-0.030 --pdeg 1 --tau_f 1e-14 --free_acc 1e-20 --refresh 12 --procs 2 --tag frat \
  > $O/pin16j11frat.log 2>&1
echo "exit $?" >> $O/pin16j11frat.log
exit
}
