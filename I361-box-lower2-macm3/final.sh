#!/bin/bash
# final.sh Q_EXTRA: join, table and stored-value checks over all ranges, with their mutations
O=/Users/nathan/Source/out-361low2
cd /Users/nathan/Source/choptuik-361box3/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY="nice -n 10 /Users/nathan/Source/venv-360n/bin/python"
P=$(sed 's/^parts //' /Users/nathan/Source/out-361box3/parts.txt)
Q=$P,$O/centre_r3.json.gz:$O/box_r4:16,$O/centre_r4.json.gz:$O/box_r5:2$1
S=7c2be77483b3166cd34a10144d1ce724905ddd9a1966091ef3f9b2e6f753315d
echo "parts $Q" > $O/parts.txt
run() { n=$1; shift; "$@" > $O/logs/$n.log 2>&1; echo "$n exit $? : $(grep -v '^ ' $O/logs/$n.log | tail -1 | cut -c1-200)"; }
for m in "" gap join radius; do
  run cover${m:+_$m} $PY $O/old_program/nk_box_second.py cover --parts=$Q --out=$O/cover ${m:+--mutate=$m}
done
run table_write $PY nk_box_second_table.py --parts=$Q --out=data/nk_box_second.csv --program-sha=$S
run table_check $PY nk_box_second_table.py --parts=$Q --out=data/nk_box_second.csv --check --program-sha=$S
for m in stale gap; do run table_$m $PY nk_box_second_table.py --parts=$Q --out=data/nk_box_second.csv --program-sha=$S --mutate=$m --check; done
run table_value $PY nk_box_second_table.py --parts=$Q --out=data/nk_box_second.csv --check --mutate=value --program-sha=$S
run table_md $PY nk_box_second_table.py --parts=$Q --md --program-sha=$S
run delta $PY nk_box_second_delta.py --parts=$Q
run delta_shift $PY nk_box_second_delta.py --parts=$Q --mutate=shift
echo "delta rows: $(grep -c '^delta_all' $O/logs/delta.log) delta_all, $(grep -c '^nk_runs' $O/logs/delta.log) nk_runs"
git -C /Users/nathan/Source/choptuik-361box3 status --short
