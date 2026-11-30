#!/bin/bash
# #1129 route (b) measurement 2 in midpoint arithmetic (band1_rec.py --arith=mid, the default): README section
# "precond also fails; midpoint arithmetic and its amended criteria". One process at a time, nice 15.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
REF=ampl_D1000_b641.npz; ST=D1000_kc240_xl_fm0.npz; MOB=$S/mob1129
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_b1.txt; }
py() { nm=$1; shift; log $nm start; nice -n 15 $PY "$@" > $nm.log 2>&1; log $nm "rc $? end"; }
run() { nm=$1; shift; py $nm band1_rec.py run $REF $ST $MOB --out=$nm.npz "$@"; }
cmpr() { py cmp_$1 band1_rec.py cmp $1.npz band1_D1000_b641.npz --ref2=band1_D1000_b900.npz --json=cmp_$1.json; }
log jobB3 "start (arith mid)"
run band1_D1000_b641 --prec=641
run band1_D1000_b900 --prec=900
py band1_refcheck_D1000 band1_rec.py refcheck band1_D1000_b641.npz $REF r0_D1000.json --json=band1_refcheck_D1000.json
for b in 106 212; do for s in 0 1; do run band1_D1000_b${b}_s$s --prec=$b --seed=$s; cmpr band1_D1000_b${b}_s$s; done; done
run band1_D1000_cond106 --prec=641 --A0bits=106
cmpr band1_D1000_cond106
run band1_D1000_b106_F641 --prec=106 --Fbits=641
cmpr band1_D1000_b106_F641
py judge_band1_D1000 band1_rec.py judge cmp_band1_D1000_b106_s0.json cmp_band1_D1000_b106_s1.json cmp_band1_D1000_b212_s0.json cmp_band1_D1000_b212_s1.json --json=judge_band1_D1000.json
log jobB3 done
exit
}
