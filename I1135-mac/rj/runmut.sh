#!/bin/bash
{
for m in i2 far P1 nu; do
  nice -n 10 /Users/nathan/venv-314/bin/python rj_check.py --mutate=$m > mut_$m.log 2>&1
  echo "exit $?" >> mut_$m.log
done
echo done > mut_all.done
exit
}
