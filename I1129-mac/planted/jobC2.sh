#!/bin/bash
# #1129 b_0's carry (README "b_0's carry to the join", 08:04 UTC), D 1e3 a = 2 pilot, after jobC1: the reference stepper
# with g, g160, the plants and d_P, then one stepper per P-bit series, then carry_join.py and its two controls.
# One heavy lane, nice 10; it waits for jobC1's last line (cap 3 h).
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
n=0
until grep -q "jobC1 done" runs_c.txt || [ $n -ge 1080 ]; do sleep 10; n=$((n + 1)); done
grep -q "jobC1 done" runs_c.txt || { log jobC2 "jobC1 not done after 3 h: stop"; exit 1; }
log jobC2 start
REF=fam_D1000_a2_b1302.npz
C=carry
T=$C/step_ref_D1000
log $T start
timeout 14400 nice -n 10 $PY a1_step.py run $REF $ST/D1000.npz --lin=1 --hk0=hrun/h_D1000_a2_k0.npz --m0=-38.34 \
  --dstart=$C/ser_D1000_a2_b106.npz,$C/ser_D1000_a2_b213.npz,$C/ser_D1000_a2_b425.npz \
  --save=$T.npz --json=$T.json > $T.log 2>&1; log $T "rc $? end"
for B in 106 213 425; do
  T=$C/step_b${B}_D1000
  log $T start
  timeout 10800 nice -n 10 $PY a1_step.py run $C/ser_D1000_a2_b$B.npz $ST/D1000.npz --lin=1 --e1gate=0 \
    --save=$T.npz --json=$T.json > $T.log 2>&1; log $T "rc $? end (rc 1 expected: E1 on the unconverged split)"
done
J="$C/step_ref_D1000.npz --lo=106:$C/step_b106_D1000.npz,213:$C/step_b213_D1000.npz,425:$C/step_b425_D1000.npz"
J="$J --cmp=106:$C/cmp_D1000_a2_b106_K499.json,213:$C/cmp_D1000_a2_b213_K499.json,425:$C/cmp_D1000_a2_b425_K499.json"
nice -n 15 $PY carry_join.py $J --m0=-38.34 --json=$C/carry_D1000.json > $C/carry_D1000.log 2>&1; log carry_D1000 "rc $?"
nice -n 15 $PY carry_join.py $J --m0=-38.34 --mutate=dd > $C/carry_D1000_mdd.log 2>&1; log carry_D1000_mdd "rc $?"
nice -n 15 $PY carry_join.py $J --m0=-38.34 --mutate=plant > $C/carry_D1000_mplant.log 2>&1; log carry_D1000_mplant "rc $?"
log jobC2 done
exit
}
