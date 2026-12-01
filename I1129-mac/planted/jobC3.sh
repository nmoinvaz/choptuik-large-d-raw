#!/bin/bash
# #1129 b_0's carry (README "b_0's carry to the join", 08:04 UTC), D 2000 a = 2, after jobC2: the kappa = 0 hooked series
# at 641 bits and the 425-, 213- and 106-bit series, all to K 1099; once jobF6's 2601-bit series lands, the hooked run's
# check at order N - 1 and each series' cmp at order N with the scale controls; then, if the D 1e3 pilot's measure was
# valid (carry_D1000 rc 0), the reference stepper with --lin=1 and the carry variants, and carry_join (K2 by J_dec
# if the pilot's decomposition rule held). One heavy lane, nice 10.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST2=$S/states/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
MOB=$S/mob1129
MOBH=$S/mob1129h
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
n=0
until grep -q "jobC2 done" runs_c.txt || [ $n -ge 2880 ]; do sleep 10; n=$((n + 1)); done
grep -q "jobC2 done" runs_c.txt || { log jobC3 "jobC2 not done after 8 h: stop"; exit 1; }
log jobC3 start
C=carry
T=$C/h_D2000_a2_k0
log $T start
B0K=0 timeout 14400 nice -n 10 $PY ampl.py run $ST2 $MOBH 1099 641 $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
for B in 425 213 106; do
  T=$C/ser_D2000_a2_b$B
  log $T start
  timeout 14400 nice -n 10 $PY ampl.py run $ST2 $MOB 1099 $B $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
done
REF=fam_D2000_a2_b2601.npz
n=0
until grep -q "fam_D2000_a2_b2601 rc" runs_f.txt || [ $n -ge 8640 ]; do sleep 10; n=$((n + 1)); done
grep -q "fam_D2000_a2_b2601 rc 0" runs_f.txt || { log jobC3 "jobF6's series not landed (or rc != 0) after 24 h: stop"; exit 1; }
T=$C/cmp_D2000_hk0_K998
nice -n 15 $PY ampl.py cmp $C/h_D2000_a2_k0.npz $REF 641 --K=998 --json=$T.json > $T.log 2>&1; log $T "rc $?"
for B in 106 213 425; do
  T=$C/cmp_D2000_a2_b${B}_K999
  nice -n 15 $PY ampl.py cmp $C/ser_D2000_a2_b$B.npz $REF $B --K=999 --json=$T.json > $T.log 2>&1; log $T "rc $?"
  nice -n 15 $PY ampl.py cmp $C/ser_D2000_a2_b$B.npz $REF $B --K=999 --mutate=scale > ${T}_scale.log 2>&1
  log ${T}_scale "rc $?"
  nice -n 15 $PY ampl.py cmp $C/ser_D2000_a2_b$B.npz $REF $B --K=999 --mutate=scale_km1 > ${T}_km1.log 2>&1
  log ${T}_km1 "rc $?"
done
grep -q "carry_D1000 rc 0" runs_c.txt || { log jobC3 "the D 1e3 measure was not valid: no D 2000 stepper"; exit 1; }
T=$C/step_ref_D2000
log $T start
timeout 28800 nice -n 10 $PY a1_step.py run $REF $ST2 --lin=1 --hk0=$C/h_D2000_a2_k0.npz \
  --dstart=$C/ser_D2000_a2_b106.npz,$C/ser_D2000_a2_b213.npz,$C/ser_D2000_a2_b425.npz \
  --save=$T.npz --json=$T.json > $T.log 2>&1; log $T "rc $? end"
J="$T.npz --cmp=106:$C/cmp_D2000_a2_b106_K999.json,213:$C/cmp_D2000_a2_b213_K999.json,425:$C/cmp_D2000_a2_b425_K999.json"
# J at D 2000 from the start differences only where the D 1e3 pilot showed the decomposition rule holds (README 08:04)
jq -e '.decomposition_holds == true' $C/carry_D1000.json > /dev/null && J="$J --dec=$T.json" && log jobC3 "K2 by J_dec"
nice -n 15 $PY carry_join.py $J --json=$C/carry_D2000_K1.json > $C/carry_D2000_K1.log 2>&1; log carry_D2000_K1 "rc $?"
nice -n 15 $PY carry_join.py $J --mutate=plant > $C/carry_D2000_K1_mplant.log 2>&1; log carry_D2000_K1_mplant "rc $?"
log jobC3 done
exit
}
