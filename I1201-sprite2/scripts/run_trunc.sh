#!/bin/bash
# Addendum A: truncation study.  Tables = `added` without the rows D < D_cut; jobs: planted (windows 0.05, 0.1) and real (model C, windows 0.05, 0.1).
source ~/venv/bin/activate
R=~/out1201b/R7; SRC=~/out1201b/tables/delta_table_added.csv
P=~/w1201b/solver/lowd_law/part2.py
for dc in 3.0125 3.014 3.016 3.018 3.020 3.022 3.024 3.026 3.028 3.030 3.032; do
  [ -s $R/tables/trunc_$dc.csv ] || python3 - "$SRC" $dc $R/tables/trunc_$dc.csv <<'PY'
import csv, sys
src, dc, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
rows = list(csv.DictReader(open(src)))
keep = [r for r in rows if float(r["D"]) >= dc - 1e-12]
w = csv.DictWriter(open(out, "w", newline=""), fieldnames=list(rows[0]))
w.writeheader(); w.writerows(keep)
print(out, len(keep), "rows of", len(rows))
PY
done
{
for dc in 3.032 3.030 3.028 3.026 3.024 3.022 3.020 3.018 3.016 3.014 3.0125; do
  echo "$dc planted_0.05_C planted --window 0.05 --errmodel C --nreal 100"
  echo "$dc planted_0.1_C planted --window 0.1 --errmodel C --nreal 100"
  echo "$dc real_C real --errmodel C --windows 0.05,0.1"
done
} | xargs -P 4 -L 1 bash -c 'dc=$0; f=$1; shift; mkdir -p '"$R"'/$dc; [ -s '"$R"'/$dc/$f.json ] || { LOWD_TABLE='"$R"'/tables/trunc_$dc.csv nice -n 10 python -B '"$P"' "$@" --out '"$R"'/$dc/$f.json > '"$R"'/$dc/$f.log 2>&1; echo "$dc $f exit $?" >> '"$R"'/exit_codes.txt; }'
echo done > $R/DONE
