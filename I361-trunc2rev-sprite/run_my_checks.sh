#!/bin/bash
# runs my check and every planted fault; one line each: exit code
cd ~/w361trunc2rev/solver/inner_conv
A="--center=$HOME/in361/inf130.json --log=$HOME/in361/inf130.log"
( ulimit -v 4500000; s=$(date +%s); nice -n 10 ~/venv/bin/python -I trunc_review2_check.py $A > ~/out361trunc2rev/my_check_full.log 2>&1; echo "trunc_review2_check.py (all) -> exit $? in $(( $(date +%s) - s )) s" )
for spec in "k0:N" "intk:E" "noac:V" "noshift:N'" "nopropD:D" "hole:K" "dropy:Z" "halfZ:Z" "cutshift:U"; do m=${spec%%:*}; o=${spec#*:}
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python -I trunc_review2_check.py $A --only="$o" --mutate=$m > /tmp/mm_$m.log 2>&1; echo "trunc_review2_check.py --only=$o --mutate=$m -> exit $? ($(grep -m1 '^FAIL' /tmp/mm_$m.log | cut -c1-60))" )
done
