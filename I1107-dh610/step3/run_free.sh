#!/bin/bash
# #1107 stage 2 (amendment 7): free solves at jP 11's first visible point (n = -39.76, pinc_0004): a from it, b from it
# with Delta + 1e-5, the controls bc (n = -61.2's pin_0001 with Delta + 1e-5, Delta free there) and c (the coupling
# mutation); judge2.py; then, only if stage 2's criteria hold, stage 3: the free march toward e = -0.065 with the turn
{
cd /home/nathan/Source/choptuik-1107-pin0 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
P=$S/step3/pin/pin16j11
O=$S/step3/free
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
EV=-0.02515359168241966
E61=-0.016335542440660475
M=hp/i1107/negn_march.py
git log --oneline -1 > $O/code.txt
for d in a b bc c; do mkdir -p $O/$d/pts && cp $P/config.json $O/$d/ || exit 1; done
cp $P/pts/pinc_0004_z0.npz $O/a/pts/ && cp $P/pts/pinc_0004_z0.npz $O/c/pts/ || exit 1
$PY $O/mkshift.py $P/pts/pinc_0004_z0.npz $O/b shift 1e-5 > $O/mkshift.txt 2>&1 || exit 1
$PY $O/mkshift.py $P/pts/pin_0001_z0.npz $O/bc shift 1e-5 >> $O/mkshift.txt 2>&1 || exit 1
nice -n 10 $PY $M at $O/a --e $EV --src pinc --jstep 1e-8 --procs 2 > $O/a.log 2>&1; echo "exit a $?" >> $O/free.log
nice -n 10 $PY $M at $O/b --e $EV --src shift --jstep 1e-8 --procs 2 > $O/b.log 2>&1; echo "exit b $?" >> $O/free.log
nice -n 10 $PY $M at $O/bc --e $E61 --src shift --jstep 1e-8 --procs 2 > $O/bc.log 2>&1; echo "exit bc $?" >> $O/free.log
nice -n 10 $PY $M at $O/c --e $EV --src pinc --jstep 1e-8 --procs 2 --mutate coupling > $O/c.log 2>&1
echo "exit c $?" >> $O/free.log
$PY $O/judge2.py $O $EV $SER >> $O/free.log 2>&1
J=$?
echo "judge2 exit $J" >> $O/free.log
[ $J -eq 0 ] || exit 1
nice -n 10 $PY $M fix $O/a --src at --e_stop -0.065 --de 1e-3 --turn --jstep 1e-8 --procs 2 --tag fix > $O/fix.log 2>&1
echo "exit fix $?" >> $O/free.log
exit
}
