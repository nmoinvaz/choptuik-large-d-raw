#!/bin/bash
# #1129 route (b) measurement 1: the w series at D 2000 (N 999), 326 then 106 bits; the 106-bit run waits for jobLad4's
# step-2 runs to end or the 326-bit run, whichever first (two heavy processes at most).
{
cd "$(dirname "$0")"
P=$(pwd)
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
S2=$S/states/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
MOB=$P/mobw
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_w.txt; }
one() { log $1 start; nice -n 10 $PY ampl.py run $S2 $MOB 999 $2 $1.npz --hmob=inf > $1.log 2>&1; log $1 "rc $? end"; }
py() { nm=$1; shift; log $nm start; nice -n 10 $PY "$@" > $nm.log 2>&1; log $nm "rc $? end"; }
one ampl_D2000_w_b326 326 &
n=0; until grep -q "step2 D1000 done" runs_step2.txt || grep -q "ampl_D2000_w_b326 rc" runs_w.txt || [ $n -ge 1440 ]; do sleep 15; n=$((n+1)); done
one ampl_D2000_w_b106 106
wait
py cmp_D2000_w_b106_b326_K999 ampl.py cmp ampl_D2000_w_b106.npz ampl_D2000_w_b326.npz 106 --K=999 --json=cmp_D2000_w_b106_b326_K999.json
py cmpc_D2000_w_b106_b326_scale ampl.py cmp ampl_D2000_w_b106.npz ampl_D2000_w_b326.npz 106 --K=999 --mutate=scale --bar=2.3e-25
py cmpc_D2000_w_b106_b326_scale_km1 ampl.py cmp ampl_D2000_w_b106.npz ampl_D2000_w_b326.npz 106 --K=999 --mutate=scale_km1 --bar=2.3e-25
py judge_wN_2pt judge_wN.py cmp_D1000_w_b106_b326_K499.json cmp_D2000_w_b106_b326_K999.json --out=judge_wN_2pt.json
log jobW2 done
exit
}
