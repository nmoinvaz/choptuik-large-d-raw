#!/bin/bash
# #1129 (b): the third D at a = 2 for J2 and the stepper (t5, 2026-12-01): D 2000, K 1450 (J 451, as at D 1e3),
# 2601 bits (dps 782; D 1e3 needed C + F = 248 decades of 392, about linear in N, so about 500 of 783 here).
# Heavy lane A after jobF4. ampl capped at 24 h; then band1_family (J2's row), then the stepper (nice 15, 6 h cap).
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
MOB=$S/mob1129
export PYTHONPATH=$S/site1129b
mkdir -p fam step
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_f.txt; }
fam() { # tag
  nice -n 15 $PY band1_family.py run $1.npz --json=fam/$1.json > fam/$1.log 2>&1; log fam_$1 "rc $?"
  pr=$($PY -c "
import json, math
s = json.load(open('fam/$1.json'))['summary']; P = json.load(open('fam/$1.json'))['meta']['prec']
print(max(P // 2, math.ceil((s['C'] + s.get('F_m', 0) + 28) / math.log10(2))) if P else 0)")
  log fam_$1 "P_r $pr"
  nice -n 15 $PY band1_family.py run $1.npz --round=$pr --json=fam/$1_r.json > fam/$1_r.log 2>&1; log fam_$1_r "rc $?"
}
T=fam_D2000_a2_b2601
log $T start
timeout 86400 nice -n 10 $PY ampl.py run $ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz $MOB 1450 2601 \
  $T.npz --hmob=2 > $T.log 2>&1
rc=$?; log $T "rc $rc end"
if [ $rc -eq 0 ]; then
  fam $T
  log run_D2000 start
  timeout 21600 nice -n 15 $PY a1_step.py run $T.npz $ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz \
    --json=step/run_D2000.json > step/run_D2000.log 2>&1; log run_D2000 "rc $? end"
fi
log jobF6 done
exit
}
