#!/bin/bash
# #1153 M 384 on macm3, t5's switch rule (hc 2026-12-05 21:0x UTC): the probe of the M 384 seed resampled from dh610's M 320
# D 3.030 state (probeq384V, |F| 1.11e-3) is 12.0x below call 2 of the quadratic-start run (1.33e-2, cut 0.997, lam 1/128, chain
# stopped by its cut rule 22:42:37 UTC). The solve runs from the seed with chain_q's flags for the last D (tol 1e-28), then one replan.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153
F=$RAW/I1153-macm3
OUT=$F/m384
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is nice -n 10 python3 i1153/pilot.py $OUT/seed384_from320_D3.0300.npz $OUT --D 3.030 --it_max 12 --tag q384s \
  --threads 8 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --A 2.5e-3 >> $F/chain_m384.log 2>&1
rc=$?; echo $rc > $F/seed3030.exit
if [ $rc -eq 0 ] && [ "$(jq -r .converged $OUT/q384s_D3.0300_M384.json)" = "true" ]; then
  caffeinate -is nice -n 10 python3 i1153/pilot.py $OUT/q384s_D3.0300_M384.npz $OUT --replan --tag q384sr --threads 8 \
    --A 2.5e-3 >> $F/chain_m384.log 2>&1
  echo $? > $F/seed3030r.exit
fi
