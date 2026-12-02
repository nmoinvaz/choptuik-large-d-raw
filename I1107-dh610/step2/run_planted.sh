#!/bin/bash
# #1107 bars 1-2 at the final corrector and with the fixed-e path (negn_cont.py planted --path arc|fix): each problem by
# its own criteria (must PASS, exit 0) and by the other's (the control: must FAIL, exit 1); 2 processes at a time
{
cd /home/nathan/Source/choptuik-1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step2/planted3
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p $O
git log --oneline -1 > $O/code.txt
for P in arc fix; do
  for W in bratu pole; do
    $PY hp/i1107/negn_cont.py planted $W --path $P --out $O/${W}_${P}.jsonl > $O/${W}_${P}.log 2>&1; echo "exit $?" >> $O/${W}_${P}.log &
  done
  wait
  for W in bratu pole; do
    X=pole; [ $W = pole ] && X=bratu
    $PY hp/i1107/negn_cont.py planted $W --path $P --criteria $X --out $O/${W}_${P}_crit_${X}.jsonl > $O/${W}_${P}_crit_${X}.log 2>&1; echo "exit $?" >> $O/${W}_${P}_crit_${X}.log &
  done
  wait
done
exit
}
