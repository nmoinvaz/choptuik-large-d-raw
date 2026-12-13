#!/bin/bash
# chainA_rp.sh : lane A (t5, 2026-12-13 15:28 and 15:49 UTC): after nh3109375c ends, check converged True and |Delta - Delta0| <= 1e-6,
# then replan every segment and re-converge in the same folder as nh3109375cf (--tol 1e-26 per t5 15:49); 10 threads.
S=$HOME/Source; F=$S/raw-1274/I1153-mm5/frontier/D3.0109375c
D0=2.0793338098722525616665132685094832042112741796935
J=$F/nh3109375c_D3.010937_M320.json; ST=$F/nh3109375c_D3.010937_M320.npz
while ! grep -q '^job rc' $F/run.log; do sleep 20; done
ok=$($S/venv-1274/bin/python -I - "$J" "$D0" "$ST" <<'PY'
import json, os, sys
from decimal import Decimal
j = json.load(open(sys.argv[1]))
d = abs(Decimal(j["Delta_str"]) - Decimal(sys.argv[2]))
print("yes" if j["converged"] is True and d <= Decimal("1e-6") and os.path.exists(sys.argv[3]) else "no", j["converged"], j["reason"], d)
PY
)
echo "$(date -u '+%H:%M:%S') chainA_rp check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/i1274-scratch/pj.sh $F/run_rp.out $ST $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh3109375cf --tol 1e-26 --floor_cut 10 --threads 10 ;;
  *) echo "$(date -u '+%H:%M:%S') chainA_rp: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
