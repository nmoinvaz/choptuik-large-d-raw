#!/bin/bash
# #668 step 2: plain controls, then (only if they pass) the judged floor run, then the five control mutations.
{
CODE=/Users/nathan/Source/choptuik-668/solver/inner_amp
OUT=/Users/nathan/Source/raw-i668-push/I668-macm3/oracle
PY=/Users/nathan/venv-314/bin/python
cd "$CODE" || exit 1
timeout 3600 nice -n 10 $PY pade_far_floor.py controls "$OUT" --procs=3 > "$OUT/logs/controls.log" 2>&1
RC=$?
echo "controls exit $RC" >> "$OUT/exit_codes.txt"
if [ $RC -ne 0 ]; then echo "STOPPED: plain controls failed" >> "$OUT/exit_codes.txt"; exit 1; fi
timeout 7200 nice -n 10 $PY pade_far_floor.py floor "$OUT" --procs=3 > "$OUT/logs/floor.log" 2>&1
echo "floor exit $?" >> "$OUT/exit_codes.txt"
for m in start_off toy_eps family_offset err_x10 free_pinned; do
  timeout 3600 nice -n 10 $PY pade_far_floor.py controls "$OUT" --procs=3 --mutate=$m > "$OUT/logs/controls_$m.log" 2>&1
  echo "controls mutate $m exit $?" >> "$OUT/exit_codes.txt"
done
echo ALL_DONE >> "$OUT/exit_codes.txt"
exit
}
