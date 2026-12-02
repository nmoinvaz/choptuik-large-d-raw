#!/bin/bash
{
for m in bx fpole row sbp2 c2; do
  nice -n 10 /Users/nathan/venv-314/bin/python check_row16b.py --mutate=$m > check_mut_$m.log 2>&1
  echo "exit $?" >> check_mut_$m.log
done
echo done > mut.done
exit
}
