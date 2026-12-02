#!/bin/bash
# #1107 amendment 6: as run_pin2.sh with the chord's cut tau = 4e-6. Gates: checkA passes, checkB fails, and rDF at
# jP 11's pinned point at n = -61.2 stays at the resolution (<= 1e-18) as at tau 1e-9; then the marches (pinc)
{
cd /home/nathan/Source/choptuik-1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
TAU=4e-6
git log --oneline -1 > $O/code3.txt
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkA --check $O/checkA/pts/hp_81301_z0.npz --shift 1e-8 --tag check3 \
  --tau $TAU --csv $O/checks3.csv > $O/checkA3.log 2>&1 &
PA=$!
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkB --check $O/checkB/pts/fix1_0004_z0.npz --shift 1e-4 --tag check3 \
  --tau $TAU --csv $O/checks3.csv > $O/checkB3.log 2>&1 &
PB=$!
wait $PA; EA=$?
wait $PB; EB=$?
echo "exit checkA3 $EA (determined, must be 0)" >> $O/checks3.log
echo "exit checkB3 $EB (free, must be 1)" >> $O/checks3.log
if [ $EA -ne 0 ] || [ $EB -ne 1 ]; then
  echo "controls misbehave: marches not started" >> $O/checks3.log
  exit 1
fi
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --check $O/pin16j11/pts/pin_0001_z0.npz --shift 0 --tag check3 \
  --tau $TAU --csv $O/checks3.csv > $O/check61_3.log 2>&1
echo "exit check61 $? (n = -61.2, must be 1)" >> $O/checks3.log
R=$(awk -F, '$1 == "check3" && $5 + 0 < -60 && $5 + 0 > -62 {print $9}' $O/checks3.csv | tail -1)
echo "rDF at n = -61.2: $R (must be <= 1e-18)" >> $O/checks3.log
if ! awk -v r="$R" 'BEGIN {exit !(r != "" && r + 0 <= 1e-18)}'; then
  echo "rDF depends on tau: marches not started" >> $O/checks3.log
  exit 1
fi
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j11 --series $SER --src pin --e0 -0.016335542440660475 \
  --e_stop -0.045 --de 2.5e-3 --tau $TAU --procs 2 --tag pinc > $O/pin16j11c.log 2>&1 &
nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j9 --series $SER --src start --e0 -0.013835542440660474 \
  --e_stop -0.045 --de 2.5e-3 --tau $TAU --procs 2 --tag pinc > $O/pin16j9c.log 2>&1 &
wait
echo "marches done" >> $O/checks3.log
exit
}
