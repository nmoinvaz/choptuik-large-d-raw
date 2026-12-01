#!/bin/bash
# #1129 the b_0 run through the horizon recurrence, pilot at D 250 (README "b_0 through the horizon recurrence",
# 2026-12-01 05:05 UTC). Waits for the seed control (two heavy processes at most).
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
i=0
while ! grep -q "b0_D1000_a2_seed rc" runs_step.txt && [ $i -lt 240 ]; do sleep 15; i=$((i+1)); done
log jobH1 start
one h_D250_a2_k0 $ST/D250.npz 500 641 2 0
one h_D250_a2_kc $ST/D250.npz 500 641 2 $KC
R=fam_D250_a2_b641.npz
A="hrun/h_D250_a2_k0.npz --k0=0 --ctrl=hrun/h_D250_a2_kc.npz --kc=$KC"
join hj_D250 $R $A --json=hrun/hj_D250.json
join hj_D250_lin $R $A --Jmax=122 --json=hrun/hj_D250_lin.json
join hj_D250_lin_mref $R $A --Jmax=122 --mutate=ref
join hj_D250_lin_mkc $R $A --Jmax=122 --mutate=kc
log jobH1 done
exit
}
