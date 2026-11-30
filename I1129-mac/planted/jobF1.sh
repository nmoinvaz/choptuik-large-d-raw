#!/bin/bash
# #1129 measurement 3: the Moebius-family series at D 250 and D 1e3 (README, measurement 3 and its amendments), two lanes
# at nice 10; each series is analysed by band1_family.py when it ends, then rounded to P_r (K1).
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
  one fam_D250_a0_b641 $ST/D250.npz 400 641 0
  one fam_D250_a0.25_b641 $ST/D250.npz 400 641 0.25
  one fam_D250_a0.5_b641 $ST/D250.npz 400 641 0.5
  one fam_D250_a1_b641 $ST/D250.npz 400 641 1
  one fam_D250_a2_b641 $ST/D250.npz 500 641 2
  one fam_D250_a4_b641 $ST/D250.npz 650 641 4
  one fam_D250_a0_b326 $ST/D250.npz 400 326 0
  one fam_D250_a4_b326 $ST/D250.npz 650 326 4
  one fam_D250_winf_b641 $ST/D250.npz 824 641 inf
  one fam_D1000_a4_b641 $ST/D1000.npz 950 641 4
  one fam_D1000_a0.5_b1302 $ST/D1000.npz 1000 1302 0.5
  one fam_D1000_a0.25_b1302 $ST/D1000.npz 1000 1302 0.25
  log laneA done
}
laneB() {
  n=0; until grep -q "jobF0 done" runs_f.txt || [ $n -ge 120 ]; do sleep 15; n=$((n+1)); done
  one fam_D1000_a1_b1302 $ST/D1000.npz 1000 1302 1
  one fam_D250_a16_b641 $ST/D250.npz 1400 641 16
  one fam_D1000_a2_b641 $ST/D1000.npz 950 641 2
  one fam_D1000_a16_b641 $ST/D1000.npz 1200 641 16
  one fam_D1000_a0_b1302 $ST/D1000.npz 1000 1302 0
  log laneB done
}
laneA &
laneB &
wait
log jobF1 done
exit
}
