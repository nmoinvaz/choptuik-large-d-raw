#!/bin/bash
# |F| of each tilted-table state on its stored plan and on a fresh plan (outward layout), by rii.py --check_only
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad
O=$S/planscan
cd /Users/nathan/Source/choptuik-tilt-inward/hp || exit 1
tail -n +2 /Users/nathan/Source/choptuik-large-d/hp/data/delta_tilted_lowD.csv | cut -d, -f1,2,3,13 | while IFS=, read -r D M chart src; do
  npz=${src%.json}.npz
  f=$O/states/$(basename "$npz")
  [ -s "$f" ] || git -C /Users/nathan/Source/raw-pinned show "origin/main:$npz" > "$f" || { echo "$D,$M,$chart,missing,," >> $O/scan.csv; continue; }
  for plan in stored own; do
    line=$(PYTHONPATH=$S/tilt/site3 nice -n 10 /Users/nathan/Source/venv-md720/bin/python i1274/rii.py $O/chk.jsonl "$f" --sigma 7 --tilt --match out --plan $plan --check_only --threads 8 --allow_unraw 2>&1 | tail -1)
    eval "F_$plan=\$(echo \"\$line\" | sed -n 's/.*|F| \([0-9.e+-]*\).*/\1/p')"
    eval "C_$plan=\$(echo \"\$line\" | sed -n 's/.*chart \([a-z ]*\) plan.*/\1/p')"
    [ -n "$(eval echo \$F_$plan)" ] || echo "$D $M $plan: $line" >> $O/errors.log
  done
  echo "$D,$M,$chart,$C_own,$F_stored,$F_own" >> $O/scan.csv
done
echo "done $(date -u '+%H:%M')" >> $O/scan.csv
