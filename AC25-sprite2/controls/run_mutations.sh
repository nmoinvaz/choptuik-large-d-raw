#!/bin/bash
# mutation controls: each command below must exit 1 (the check must be able to fail)
cd ~/wac25 && source ~/venv/bin/activate
W=solver/harmony/magnetism/wavemap_ss.py
for d in 3 3.5 4 5 6 6.5; do
  echo "== mutate=coef f0 control, d=$d"
  nice -n 10 python $W 30 80 --d=$d --only=f0 --mutate=coef | cut -c1-60,300-700 | sed 's/"seconds.*control_f0/ ... control_f0/'
  echo "exit ${PIPESTATUS[0]}"
done
echo "== lambda_1(5)=3 control that can fail: profile coefficient scaled by 1.01, f1 at d = 5, lam_1 must move"
nice -n 10 python solver/harmony/magnetism/wavemap_scan.py scan 30 80 /tmp/mut_d5.jsonl 5 --only=f1 --seed=/home/sprite/outac25/scan30/seed30_all2.jsonl > /dev/null 2>&1
nice -n 10 python - <<'PY'
import sys, json; sys.path.insert(0,'solver/harmony/magnetism')
import wavemap_ss as w, mpmath as mp
seed=[mp.mpf('7.8211927'), mp.pi/2, mp.mpf('-0.0806608'), mp.mpf(3)]
recs, ok = w.check_d('5', 30, 80, mutate=True, only='f1', seed=seed)
print(recs[-1].get('lambda1'), 'abs(lam-3) =', mp.nstr(abs(mp.mpf(recs[-1]['lambda1'])-3),3), 'solvability', recs[-1].get('solvability'))
sys.exit(0 if abs(mp.mpf(recs[-1]['lambda1'])-3) < mp.mpf('1e-20') else 1)
PY
echo "exit $?"
