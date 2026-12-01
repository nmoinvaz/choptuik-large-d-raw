#!/bin/bash
# #1129 b_0's carry (README "b_0's carry to the join", 08:04 UTC): D 1e3 a = 2 series at 106, 213, 425 bits to
# K 599, then cmp at order N against the 1302-bit reference with the scale controls. One heavy lane, nice 10.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
MOB=$S/mob1129
export PYTHONPATH=$S/site1129b
mkdir -p carry
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
REF=fam_D1000_a2_b1302.npz
for B in 106 213 425; do
  T=carry/ser_D1000_a2_b$B
  log $T start
  nice -n 10 $PY ampl.py run $ST/D1000.npz $MOB 599 $B $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
  C=carry/cmp_D1000_a2_b${B}_K499
  nice -n 15 $PY ampl.py cmp $T.npz $REF $B --K=499 --json=$C.json > $C.log 2>&1; log $C "rc $?"
  nice -n 15 $PY ampl.py cmp $T.npz $REF $B --K=499 --mutate=scale > ${C}_scale.log 2>&1; log ${C}_scale "rc $?"
  nice -n 15 $PY ampl.py cmp $T.npz $REF $B --K=499 --mutate=scale_km1 > ${C}_km1.log 2>&1; log ${C}_km1 "rc $?"
done
log jobC1 done
exit
}
