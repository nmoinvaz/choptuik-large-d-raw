#!/bin/bash
# #1129 measurement 3: jobF1.sh's lane A, restarted with D 1e3 a 4 and a 2 at 1302 bits (a 2 at 641 bits failed K1,
# margin -57.5), and D 250 a 0 at 1302 bits (its 326-bit run failed its margin); runs beside jobF2.sh.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
MOB=$S/mob1129
MOBW=$(pwd)/mobw
export PYTHONPATH=$S/site1129b
mkdir -p fam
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
one() { # tag state K prec a
  local mob=$MOB; [ "$5" = inf ] && mob=$MOBW
  log $1 start; nice -n 10 $PY ampl.py run $2 $mob $3 $4 $1.npz --hmob=$5 > $1.log 2>&1; log $1 "rc $? end"
  fam $1
}
laneA() {
  one fam_D250_a4_b326 $ST/D250.npz 650 326 4
  one fam_D250_a0_b1302 $ST/D250.npz 400 1302 0
  one fam_D1000_a4_b1302 $ST/D1000.npz 950 1302 4
  one fam_D1000_a2_b1302 $ST/D1000.npz 950 1302 2
  one fam_D250_winf_b641 $ST/D250.npz 824 641 inf
  one fam_D1000_a0.5_b1302 $ST/D1000.npz 1000 1302 0.5
  one fam_D1000_a0.25_b1302 $ST/D1000.npz 1000 1302 0.25
  log laneA done
}
laneA
log jobF3 done
exit
}
