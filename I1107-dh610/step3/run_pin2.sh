#!/bin/bash
# #1107 amendment 5: the visibility bar on Delta's gain measured from the residual (rDF). Its controls first (the e > 0
# solve must pass, the family state at n = -72.3 must fail), then rDF at jP 11's pinned point at n = -61.2, then the
# pinned marches from one state each: jP 11 from that point, jP 9 from its free state at n = -72.3 (copied as start_0004)
{
cd /home/nathan/Source/choptuik-1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
git log --oneline -1 > $O/code2.txt
nice -n 10 $PY $O/dgap.py $O/pin16j11 $O/pin16j11/pts/fix1_0004_z0.npz $O/pin16j11 $O/pin16j11/pts/pin_0001_z0.npz \
  $O/pin16j9 $O/pin16j9/pts/fix1_0004_z0.npz $O/pin16j9 $O/pin16j9/pts/fix1_0003_z0.npz > $O/dgap.txt 2>&1
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkA --check $O/checkA/pts/hp_81301_z0.npz --shift 1e-8 --tag check2 \
  --csv $O/checks2.csv > $O/checkA2.log 2>&1 &
PA=$!
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkB --check $O/checkB/pts/fix1_0004_z0.npz --shift 1e-4 --tag check2 \
  --csv $O/checks2.csv > $O/checkB2.log 2>&1 &
PB=$!
wait $PA; EA=$?
wait $PB; EB=$?
echo "exit checkA2 $EA (determined, must be 0)" >> $O/checks2.log
echo "exit checkB2 $EB (free, must be 1)" >> $O/checks2.log
if [ $EA -ne 0 ] || [ $EB -ne 1 ]; then
  echo "controls misbehave: marches not started" >> $O/checks2.log
  exit 1
fi
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --check $O/pin16j11/pts/pin_0001_z0.npz --shift 0 --tag check2 \
  --csv $O/checks2.csv > $O/check61.log 2>&1
echo "exit check61 $? (n = -61.2, measurement)" >> $O/checks2.log
cp -n $O/pin16j9/pts/fix1_0004_z0.npz $O/pin16j9/pts/start_0004_z0.npz || exit 1
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --series $SER --src pin --e0 -0.016335542440660475 \
  --e_stop -0.045 --de 2.5e-3 --procs 2 --tag pinb > $O/pin16j11b.log 2>&1 &
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j9 --series $SER --src start --e0 -0.013835542440660474 \
  --e_stop -0.045 --de 2.5e-3 --procs 2 --tag pinb > $O/pin16j9b.log 2>&1 &
wait
echo "marches done" >> $O/checks2.log
exit
}
