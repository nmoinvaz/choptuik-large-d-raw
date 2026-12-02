#!/bin/bash
# #1107 amendment 4: the controls of the visibility bar (a state where Delta is free must fail it, an e > 0 solve must
# pass), then, only if both behave, the marches with Delta pinned to #1098's series (an input) from n = -72.3 toward
# e = -0.045, jP 11 and jP 9, 2 processes each; each stops at the first point where Delta is visible
{
cd /home/nathan/Source/choptuik-1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610
O=$S/step3/pin
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=/home/nathan/i1107-in/real_D16x.json
mkdir -p $O/checkA/pts $O/checkB/pts $O/pin16j11/pts $O/pin16j9/pts
git log --oneline -1 > $O/code.txt
cp $S/step2/hp16j11/config.json $O/checkA/ && cp $S/step2/hp16j11/pts/hp_81301_z0.npz $O/checkA/pts/ || exit 1
cp $S/step3/neg16j11/config.json $O/checkB/ && cp $S/step3/neg16j11/pts/fix1_0004_z0.npz $O/checkB/pts/ || exit 1
for J in 11 9; do
  cp $S/step3/neg16j$J/config.json $O/pin16j$J/ || exit 1
  cp $S/step3/neg16j$J/pts/fix1_0003_z0.npz $S/step3/neg16j$J/pts/fix1_0004_z0.npz $O/pin16j$J/pts/ || exit 1
done
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkA --check $O/checkA/pts/hp_81301_z0.npz --shift 1e-8 --tag check \
  --csv $O/checks.csv > $O/checkA.log 2>&1 &
PA=$!
nice -n 10 $PY hp/i1107/negn_pin.py $O/checkB --check $O/checkB/pts/fix1_0004_z0.npz --shift 1e-4 --tag check \
  --csv $O/checks.csv > $O/checkB.log 2>&1 &
PB=$!
wait $PA; EA=$?
wait $PB; EB=$?
echo "exit checkA $EA (determined, must be 0)" >> $O/checks.log
echo "exit checkB $EB (free, must be 1)" >> $O/checks.log
if [ $EA -ne 0 ] || [ $EB -ne 1 ]; then
  echo "controls misbehave: marches not started" >> $O/checks.log
  exit 1
fi
for J in 11 9; do
  nice -n 10 $PY hp/i1107/negn_pin.py $O/pin16j$J --series $SER --src fix1 --e0 -0.013835542440660474 \
    --e_stop -0.045 --de 2.5e-3 --procs 2 --tag pin > $O/pin16j$J.log 2>&1 &
done
wait
echo "marches done" >> $O/checks.log
exit
}
