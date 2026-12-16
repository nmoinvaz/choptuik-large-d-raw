#!/bin/bash
# chain_m393.sh : after run_bench.sh ends (its last line "bench exit"), t5's m393 in order: old_1 (a failure is reported and the chain goes
# on), the six planchk runs (PC_FACTOR from planchk_factor.txt, t5's m394: 10), the venv decision. It stops if the bench did not reach
# its compares. It starts no job on the walk: the lanes stay held. Test overrides: CH_R, CH_Q, CH_FACTOR_FILE.
S=$HOME/Source
R=${CH_R:-$S/raw-1274/I1295-mm5/bench}; Q=${CH_Q:-$S/raw-1274/I1153-mm5/frontier/h22/planchk}
FF=${CH_FACTOR_FILE:-$S/i1274-scratch/planchk_factor.txt}
O=$R/run_bench.out
stamp() { date -u '+%F %T'; }
until grep -q "^bench exit" "$O" 2>/dev/null; do sleep 30; done
echo "$(stamp) bench ended: $(tail -n 4 "$O" | tr '\n' '|' | cut -c1-300)"
if ! grep -q "bench done" "$O"; then echo "$(stamp) CHAIN STOP: the bench did not reach its compares (report to t5)"; exit 1; fi
bash "$R/run_old.sh" > "$R/run_old.out" 2>&1; rc=$?; echo "$(stamp) run_old.sh exit $rc : $(tail -n 2 "$R/run_old.out" | tr '\n' '|' | cut -c1-300)"
F=$(cat "$FF" 2>/dev/null || echo 10)
PC_FACTOR=$F bash "$Q/run_planchk.sh" > "$Q/run_planchk.out" 2>&1; rc=$?; echo "$(stamp) run_planchk.sh exit $rc (factor $F): $(tail -n 2 "$Q/run_planchk.out" | tr '\n' '|' | cut -c1-300)"
python3 -I "$R/decide_venv.py" "$R" > "$R/decision.txt" 2>&1; echo "$(stamp) decision: $(tr '\n' '|' < "$R/decision.txt")"
echo "$(stamp) chain done"
