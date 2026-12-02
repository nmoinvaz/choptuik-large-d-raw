#!/bin/bash
{
cd "$(dirname "$0")"
for m in defs ident S K wit; do
  nice -n 10 /Users/nathan/venv-314/bin/python -u check_d.py --mutate=$m > check_d_$m.log 2>&1
  echo "$m exit $? ; $(grep -E '^part [0-9]: FAIL' check_d_$m.log | cut -c1-14 | tr '\n' ' ')"
done
echo end $(date -u '+%Y-%m-%d %H:%M')
exit
}
