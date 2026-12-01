#!/bin/bash
# #1129 H3's T2 at D 1e3 a = 2 (raw README "H3", 10:30 UTC): the step_ref run with gD and gDm (--fd=1), the profile
# (--gprof=1), g against the earlier m_0^step (--gref) and the join values
# (--save, for carry_join.py --gsave). Waits for jobC4's lane.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
n=0
until grep -q "^== jobC4 done" runs_c.txt; do sleep 60; n=$((n + 1)); [ $n -gt 300 ] && { log jobC5 "gave up waiting"; exit 1; }; done
log jobC5 start
T=carry/t2_D1000
log $T start
timeout 10800 nice -n 10 $PY a1_step.py run fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1 \
  --hk0=hrun/h_D1000_a2_k0.npz --plants=10 --m0=-38.34 --fd=1 --gprof=1 --gref=-25.99 --save=$T.npz --json=$T.json > $T.log 2>&1
log $T "rc $? end"
log jobC5 done
exit
}
