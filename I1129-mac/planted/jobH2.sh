#!/bin/bash
# #1129 the decisive b_0 run through the horizon recurrence, D 1e3, a = 2, 1302 bits, K 950 (README "b_0 through the
# horizon recurrence", 2026-12-01 05:05 UTC): kappa = 0, then the control kappa = 1 + 10^30, then h_join and C2.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
ST=$S/states
MOBH=$S/mob1129h
export PYTHONPATH=$S/site1129b
KC=1000000000000000000000000000001
mkdir -p hrun
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_h.txt; }
one() { # tag state K prec a kappa
  log $1 start; B0K=$6 nice -n 10 $PY ampl.py run $2 $MOBH $3 $4 hrun/$1.npz --hmob=$5 > hrun/$1.log 2>&1
  log $1 "rc $? end"
}
join() { # tag args...
  local t=$1; shift
  nice -n 15 $PY h_join.py "$@" > hrun/$t.log 2>&1; log $t "rc $?"
}
log jobH2 start
one h_D1000_a2_k0 $ST/D1000.npz 950 1302 2 0
join hj_D1000_k0only fam_D1000_a2_b1302.npz hrun/h_D1000_a2_k0.npz --k0=0 --json=hrun/hj_D1000_k0only.json
one h_D1000_a2_kc $ST/D1000.npz 950 1302 2 $KC
R=fam_D1000_a2_b1302.npz
A="hrun/h_D1000_a2_k0.npz --k0=0 --ctrl=hrun/h_D1000_a2_kc.npz --kc=$KC"
join hj_D1000 $R $A --json=hrun/hj_D1000.json
join hj_D1000_mref $R $A --mutate=ref
join hj_D1000_mkc $R $A --mutate=kc
log jobH2 done
exit
}
