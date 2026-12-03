#!/bin/bash
# check_whole_arb.py's parts and their controls, two chains at a time, nice 10.
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/whole || exit 1
PY=/Users/nathan/venv-314/bin/python
date -u '+%Y-%m-%d %H:%M start'
git -C /Users/nathan/Source/choptuik-1135 rev-parse HEAD
(
  nice -n 10 $PY check_whole_arb.py --part=points > points.log 2>&1; echo "points exit $?"
  nice -n 10 $PY check_whole_arb.py --part=points --mutate=true > points_true.log 2>&1; echo "points_true exit $?"
  nice -n 10 $PY check_whole_arb.py --part=lin > lin.log 2>&1; echo "lin exit $?"
  nice -n 10 $PY check_whole_arb.py --part=lin --mut=deg0 > lin_deg0.log 2>&1; echo "lin_deg0 exit $?"
  date -u '+%Y-%m-%d %H:%M chain 1 done'
) &
(
  nice -n 10 $PY check_whole_arb.py --part=sum --J=1600 --prec=1536 > sum.log 2>&1; echo "sum exit $?"
  nice -n 10 $PY check_whole_arb.py --part=sum --J=1600 --prec=1536 --p=1000 --nop > sum_nop.log 2>&1
  echo "sum_nop exit $?"
  date -u '+%Y-%m-%d %H:%M chain 2 done'
) &
wait
date -u '+%Y-%m-%d %H:%M done'
exit
}
