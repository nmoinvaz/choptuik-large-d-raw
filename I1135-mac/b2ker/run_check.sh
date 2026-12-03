#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
PY=/Users/nathan/venv-314/bin/python
O=scratch1135/b2ker
nice -n 10 $PY $O/check_b2ker.py --lean=. > $O/check_b2ker.log 2>&1
echo "check_b2ker exit $?"
for m in gamma0 exchange wit witname; do
  nice -n 10 $PY $O/check_b2ker.py --lean=. --mutate=$m > $O/check_b2ker_$m.log 2>&1
  echo "check_b2ker_$m exit $?"
done
exit
}
