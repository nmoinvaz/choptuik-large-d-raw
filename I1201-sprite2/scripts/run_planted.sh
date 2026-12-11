#!/bin/bash
# R2: planted runs on a table, up to 4 jobs at once (nice 10).  run_planted.sh TABLE OUTDIR
source ~/venv/bin/activate
TABLE=$1; OUT=$2
mkdir -p "$OUT"
export LOWD_TABLE=$TABLE
P=~/w1201b/solver/lowd_law/part2.py
{
for w in 0.7 0.4 0.2 0.1 0.05; do
  echo "planted_${w}_C planted --window $w --errmodel C --nreal 100"
done
for w in 0.05 0.1 0.2; do for p in 0.1 0.15; do
  echo "plantedP_${w}_p$p plantedP --window $w --errmodel C --p $p --nreal 100"
done; done
echo "selftest selftest"
} | xargs -P 4 -L 1 bash -c 'f=$0; [ -s '"$OUT"'/$f.json ] || { nice -n 10 python -B '"$P"' "$@" --out '"$OUT"'/$f.json > '"$OUT"'/$f.log 2>&1; echo "$f exit $?" >> '"$OUT"'/exit_codes.txt; }'
echo done > "$OUT/DONE"
