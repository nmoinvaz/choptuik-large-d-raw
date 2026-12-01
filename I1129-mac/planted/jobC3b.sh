#!/bin/bash
# #1129 b_0's carry, replacing jobC3 (stopped while it waited): t5 asked for D 2000 in od only and for A_0's own loss at
# t_J per D. D 250 a = 2 series at 106, 213 and 425 bits (K 224 = N + 100) with their cmps against the 641-bit
# reference; D 2000 a = 2: the kappa = 0 hooked series at 641 bits and the 425- and 106-bit series (K 1099; the 106-bit
# one is C2's control), with their cmps against jobF6's 2601-bit series. No stepper: the D 2000 stepper runs by hand on
# the grid the D 1e3 grid test (jobC4) selects. One heavy lane, nice 10.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
ST2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
MOB=$S/mob1129
MOBH=$S/mob1129h
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
log jobC3b start
C=carry
cmps() {  # series, reference, bits, K
  local n=$(basename $1 .npz); local T=$C/cmp_${n#ser_}_K$4
  nice -n 15 $PY ampl.py cmp $1 $2 $3 --K=$4 --json=$T.json > $T.log 2>&1; log $T "rc $?"
  nice -n 15 $PY ampl.py cmp $1 $2 $3 --K=$4 --mutate=scale > ${T}_scale.log 2>&1; log ${T}_scale "rc $?"
  nice -n 15 $PY ampl.py cmp $1 $2 $3 --K=$4 --mutate=scale_km1 > ${T}_km1.log 2>&1; log ${T}_km1 "rc $?"
}
for B in 106 213 425; do
  T=$C/ser_D250_a2_b$B
  log $T start
  timeout 3600 nice -n 10 $PY ampl.py run $ST/D250.npz $MOB 224 $B $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
  cmps $T.npz fam_D250_a2_b641.npz $B 124
done
T=$C/h_D2000_a2_k0
log $T start
B0K=0 timeout 14400 nice -n 10 $PY ampl.py run $ST2 $MOBH 1099 641 $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
nice -n 15 $PY ampl.py cmp $T.npz fam_D2000_a2_b2601.npz 641 --K=998 --json=$C/cmp_D2000_hk0_K998.json \
  > $C/cmp_D2000_hk0_K998.log 2>&1; log $C/cmp_D2000_hk0_K998 "rc $?"
for B in 425 106; do
  T=$C/ser_D2000_a2_b$B
  log $T start
  timeout 14400 nice -n 10 $PY ampl.py run $ST2 $MOB 1099 $B $T.npz --hmob=2 > $T.log 2>&1; log $T "rc $? end"
  cmps $T.npz fam_D2000_a2_b2601.npz $B 999
done
log jobC3b done
exit
}
