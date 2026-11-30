#!/bin/bash
# #1129 measurement 3, lane B from 23:38 UTC (t5: D 1e3 rows for a 0, 1/4, 1/2 dropped; the deciding
# a 1, 2, 4, 16 first). Adopts jobF2.sh's running D 1e3 a 16 series. Runs beside jobF4.sh.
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
adopt() { # pid tag: a series started by a stopped lane script; its ampl rc is not seen
  local i=0
  while kill -0 $1 2>/dev/null && [ $i -lt 720 ]; do sleep 30; i=$((i+1)); done
  if kill -0 $1 2>/dev/null; then log $2 "still running after 6 h: lane stops"; exit 1; fi
  if [ -f $2.npz ] && grep -q "log norm at orders" $2.log; then
    log $2 "end (adopted: ampl rc not seen; npz and closing log lines present)"; fam $2
  else
    log $2 "end (adopted): no npz or closing log lines, skipped"
  fi
}
laneB() {
  adopt 45292 fam_D1000_a16_b641
  one fam_D250_a16_b641 $ST/D250.npz 1400 641 16
  one fam_D1000_a1_b1302 $ST/D1000.npz 1000 1302 1
  one fam_D250_winf_b641 $ST/D250.npz 824 641 inf
  log laneB done
}
laneB
log jobF5 done
exit
}
