#!/bin/bash
# rii.py's checks on the rebased branch's build (site4)
cd /Users/nathan/Source/choptuik-tilt-main/hp
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/tilt/site4
PY=/Users/nathan/Source/venv-md720/bin/python
O=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/tiltmain
echo "$(date -u +%H:%M) start" > $O/summary.txt
nice -n 5 $PY i1274/rii.py planted > $O/planted.log 2>&1; echo "planted rc $?" >> $O/summary.txt
nice -n 5 $PY i1274/rii.py planted --mutate=shift > $O/planted_shift.log 2>&1; echo "planted --mutate=shift rc $? (must be nonzero)" >> $O/summary.txt
nice -n 5 $PY i1274/rii.py $O/reload.jsonl /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/resolved/nh3110r_D3.0110_M320_newton.npz --sigma 9 --tilt --plan stored --check_only --threads 8 --allow_unraw > $O/reload.log 2>&1; echo "reload rc $?" >> $O/summary.txt
nice -n 5 $PY i1274/rii.py $O/reload.jsonl /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/resolved/nh3110r_D3.0110_M320_newton.npz --sigma 9 --tilt --plan stored --check_only --threads 8 --allow_unraw --mutate chart > $O/reload_chart.log 2>&1; echo "reload --mutate chart rc $?" >> $O/summary.txt
nice -n 5 $PY i1274/rii.py $O/m128.jsonl /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/matchout/tn_m128_out.npz --sigma 6.3318 --tilt --match out --plan stored --storage block --tol 1e-15 --threads 8 --allow_unraw > $O/m128_block.log 2>&1; echo "m128 block rc $?" >> $O/summary.txt
echo "$(date -u +%H:%M) end" >> $O/summary.txt
