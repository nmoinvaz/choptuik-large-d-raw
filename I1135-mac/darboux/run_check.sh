#!/bin/bash
{
D=/Users/nathan/Source/choptuik-1135/lean/scratch1135/raw/I1135-mac/darboux
cd "$D" || exit 1
for m in none drop shift branch wit; do
  if [ $m = none ]; then o=check_darboux.log; a=""; else o=check_darboux_$m.log; a="--mutate=$m"; fi
  /usr/bin/time -p nice -n 10 /Users/nathan/venv-314/bin/python check_darboux.py $a --lean=/Users/nathan/Source/choptuik-1135/lean > $o 2> ${o%.log}.time
  echo "$m exit $?" >> run_check.log
done
echo done >> run_check.log
exit
}
