#!/bin/bash
# #1129 route (b) measurement 2: band 1's own recurrence at D 1e3 (criteria in ../README.md, 20:51 UTC). One process at
# a time at nice 15 (each run about 2-4 min).
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
REF=ampl_D1000_b641.npz; ST=D1000_kc240_xl_fm0.npz; MOB=$S/mob1129
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_b1.txt; }
py() { nm=$1; shift; log $nm start; nice -n 15 $PY "$@" > $nm.log 2>&1; log $nm "rc $? end"; }
run() { nm=$1; shift; py $nm band1_rec.py run $REF $ST $MOB --out=$nm.npz "$@"; }
py band1_planted band1_rec.py planted $MOB
py band1_planted_ctlNa band1_rec.py planted $MOB --mutate=Na
py band1_planted_p800 band1_rec.py planted $MOB --prec=800
run band1_D1000_b641 --prec=641
py band1_refcheck_D1000 band1_rec.py refcheck band1_D1000_b641.npz $REF r0_D1000.json --json=band1_refcheck_D1000.json
for b in 106 212; do for s in 0 1; do
  run band1_D1000_b${b}_s$s --prec=$b --seed=$s
  py cmp_band1_D1000_b${b}_s$s band1_rec.py cmp band1_D1000_b${b}_s$s.npz band1_D1000_b641.npz --json=cmp_band1_D1000_b${b}_s$s.json
done; done
run band1_D1000_cond106 --prec=641 --A0bits=106
py cmp_band1_D1000_cond106 band1_rec.py cmp band1_D1000_cond106.npz band1_D1000_b641.npz --json=cmp_band1_D1000_cond106.json
run band1_D1000_b106_F641 --prec=106 --Fbits=641
py cmp_band1_D1000_b106_F641 band1_rec.py cmp band1_D1000_b106_F641.npz band1_D1000_b641.npz --json=cmp_band1_D1000_b106_F641.json
py judge_band1_D1000 band1_rec.py judge cmp_band1_D1000_b106_s0.json cmp_band1_D1000_b106_s1.json cmp_band1_D1000_b212_s0.json cmp_band1_D1000_b212_s1.json --json=judge_band1_D1000.json
log jobB1 done
exit
}
