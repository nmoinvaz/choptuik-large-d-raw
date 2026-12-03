#!/bin/bash
# #668 Step 1: the frozen E6 estimator's controls (plants mutations on D1-D5, the real series, its two mutations).
# Two chains: A = plants mutations, B = real series (real.json first: scale1.03 reads it).
{
CODE=/Users/nathan/Source/choptuik-668/solver/inner_amp
OUT=/Users/nathan/Source/raw-i668-push/I668-macm3/step1
PY=/Users/nathan/venv-314/bin/python
cd "$CODE" || exit 1
chainA() {
  for m in unweighted err_reversed noise1000 err_flat; do
    nice -n 10 $PY pade_farend_w.py plants "$OUT" --mutate=$m > "$OUT/logs/plants_$m.log" 2>&1
    echo "plants $m exit $?" >> "$OUT/exit_codes.txt"
  done
  echo A_DONE >> "$OUT/exit_codes.txt"
}
chainB() {
  nice -n 10 $PY pade_farend_w.py real "$OUT" > "$OUT/logs/real.log" 2>&1
  echo "real exit $?" >> "$OUT/exit_codes.txt"
  for m in scale1.03 sigma7; do
    nice -n 10 $PY pade_farend_w.py real "$OUT" --mutate=$m > "$OUT/logs/real_$m.log" 2>&1
    echo "real $m exit $?" >> "$OUT/exit_codes.txt"
  done
  echo B_DONE >> "$OUT/exit_codes.txt"
}
chainA &
chainB &
wait
echo ALL_DONE >> "$OUT/exit_codes.txt"
exit
}
