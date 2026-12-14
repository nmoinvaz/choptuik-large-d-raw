#!/bin/bash
# t5's order (hc 08:15 UTC 14 Dec, #1153): when gamma22 ends, its 10 cores take R1's floor run:
# pilot.py <R1 _fail> <R1fin> --tag fin3109375h22 --threads 10 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4, no --D, no --Delta0, as ordered
S=${S:-$HOME/Source/i1274-scratch}; H=${H:-$HOME/Source/raw-1274/I1153-mm5/frontier/h22}
PY=${PY:-$HOME/Source/venv-1274/bin/python}; T="$PY -I $S/r1fin_tools.py"; PJO=${PJO:-bash $S/pjo.sh}
G=${G:-$HOME/Source/raw-1274/I1274-mm5/d31090625_m320_h22/rii_m320_block.log}; GP=${GP:-40059}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $H/probe_stop.txt; }
until grep -q "^job rc" $G 2>/dev/null; do
  if ! kill -0 $GP 2>/dev/null && ! grep -q "^job rc" $G 2>/dev/null; then log "chain5: gamma22's job (pid $GP) ended without a job rc line, R1fin not started"; exit 0; fi
  sleep ${POLL:-30}
done
log "chain5: gamma22 ended ($(grep '^job rc' $G | tail -n 1)); starting R1fin"
ST=$H/R1/nh3109375h22_D3.010937_M320_fail.npz
[ -f $ST ] || { log "chain5: STOP, $ST missing"; exit 0; }
mkdir -p $H/R1fin
NICE=10 $PJO $H/run_R1fin.out $ST $H/R1fin --tag fin3109375h22 --threads 10 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4
RJ=$(ls $H/R1fin/fin3109375h22_D*_M320.json 2>/dev/null | head -n 1); RL=${RJ%.json}.jsonl
[ -n "$RJ" ] || { log "R1fin check: no json (the pilot ended without one)"; log "chain5 done"; exit 0; }
log "R1fin check: $($T check $RJ $RL 2>&1)"
log "chain5 done"
