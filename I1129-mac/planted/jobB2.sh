#!/bin/bash
# #1129 route (b) measurement 2, rerun with arb_mat.solve's precond algorithm (band1_rec.py --solve, default precond):
# jobB1's 641-bit reference took FLINT's interval LU (prec > 10 M) and is kept as band1_D1000_b641_lu. The 106- and
# 212-bit runs of jobB1 took precond (FLINT's default below 481 bits at M 48) and are reused. One process at a time.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
REF=ampl_D1000_b641.npz; ST=D1000_kc240_xl_fm0.npz; MOB=$S/mob1129
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_b1.txt; }
py() { nm=$1; shift; log $nm start; nice -n 15 $PY "$@" > $nm.log 2>&1; log $nm "rc $? end"; }
run() { nm=$1; shift; py $nm band1_rec.py run $REF $ST $MOB --out=$nm.npz "$@"; }
cmpr() { py cmp_$1 band1_rec.py cmp $1.npz band1_D1000_b641.npz --json=cmp_$1.json; }
py band1_planted band1_rec.py planted $MOB
py band1_planted_ctlNa band1_rec.py planted $MOB --mutate=Na
py band1_planted_p800 band1_rec.py planted $MOB --prec=800
log band1_probe_NM start
for dm in "40 8" "40 16" "40 32" "100 8" "200 8"; do set -- $dm; echo "== D $1 M $2"; nice -n 15 $PY band1_rec.py planted $MOB --D=$1 --M=$2 --prec=900; echo "rc $?"; done > band1_probe_NM.log 2>&1
log band1_probe_NM end
run band1_D1000_b641 --prec=641
py band1_refcheck_D1000 band1_rec.py refcheck band1_D1000_b641.npz $REF r0_D1000.json --json=band1_refcheck_D1000.json
for b in 106 212; do for s in 0 1; do cmpr band1_D1000_b${b}_s$s; done; done
run band1_D1000_cond106 --prec=641 --A0bits=106
cmpr band1_D1000_cond106
run band1_D1000_b106_F641 --prec=106 --Fbits=641
cmpr band1_D1000_b106_F641
py judge_band1_D1000 band1_rec.py judge cmp_band1_D1000_b106_s0.json cmp_band1_D1000_b106_s1.json cmp_band1_D1000_b212_s0.json cmp_band1_D1000_b212_s1.json --json=judge_band1_D1000.json
log jobB2 done
exit
}
