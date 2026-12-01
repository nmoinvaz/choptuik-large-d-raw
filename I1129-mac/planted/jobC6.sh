#!/bin/bash
# #1129 b_0's carry at D 1e3 a = 2 in od (t5 09:33): if T2 passes (raw README "H3", K3 void, T2 in its place), the
# 425-, 106- and 213-bit steppers with --save, then carry_join.py (README "b_0's carry to the join", 08:04) without
# --m0 (K1 keeps m_0^step from g, README "H3" 10:30), and its two controls. Waits for jobC5 in the same lane.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
n=0
until grep -q "^== jobC5 done" runs_c.txt; do sleep 60; n=$((n + 1)); [ $n -gt 480 ] && { log jobC6 "gave up waiting"; exit 1; }; done
grep -q "^== carry/t2_D1000 rc 0 end" runs_c.txt || { log jobC6 "T2 at D 1e3 did not pass: carry not judged"; exit 1; }
log jobC6 start
C=carry
for B in 425 106 213; do
  T=$C/step_b${B}_D1000
  log $T start
  timeout 10800 nice -n 10 $PY a1_step.py run $C/ser_D1000_a2_b$B.npz $ST/D1000.npz --lin=1 --e1gate=0 \
    --save=$T.npz --json=$T.json > $T.log 2>&1; log $T "rc $? end (rc 1 expected: E1 on the unconverged split)"
done
J="$C/step_ref_D1000.npz --lo=106:$C/step_b106_D1000.npz,213:$C/step_b213_D1000.npz,425:$C/step_b425_D1000.npz"
J="$J --cmp=106:$C/cmp_D1000_a2_b106_K499.json,213:$C/cmp_D1000_a2_b213_K499.json,425:$C/cmp_D1000_a2_b425_K499.json"
nice -n 15 $PY carry_join.py $J --json=$C/carry_D1000.json > $C/carry_D1000.log 2>&1; log carry_D1000 "rc $?"
nice -n 15 $PY carry_join.py $J --mutate=dd > $C/carry_D1000_mdd.log 2>&1; log carry_D1000_mdd "rc $?"
nice -n 15 $PY carry_join.py $J --mutate=plant > $C/carry_D1000_mplant.log 2>&1; log carry_D1000_mplant "rc $?"
log jobC6 done
exit
}
