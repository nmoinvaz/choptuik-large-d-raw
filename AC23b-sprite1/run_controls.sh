#!/bin/zsh
# planted-zero and mutation controls of the winding count (checks (e), (c) through wind)
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/checks/controls.jsonl
W() { nice -n 10 python ks_det.py wind "$@" --jsonl=$J 2>&1 | grep -v Warn; }
# (e) planted conjugate pair inside / outside the rectangle (expected count: base + 2 / base)
W $O/e3_xm2.json -0.2 12 10 --tag=plain_e3
W $O/e3_xm2.json -0.2 12 10 --plant="2.5+1j;2.5-1j" --tag=plant_inside_e3
W $O/e3_xm2.json -0.2 12 10 --plant="20+1j;20-1j" --tag=plant_outside_e3
W $O/p2_D3_xm2.json -0.2 80 25 --plant="40+3j;40-3j" --tag=plant_inside_p2D3
W $O/p2_D3_xm2.json -0.2 80 25 --plant="40+30j;40-30j" --tag=plant_outside_p2D3
W $O/p3_D3_xm2.json -0.2 7100 100 --h0=5 --plant="3000+20j;3000-20j" --tag=plant_inside_p3D3
# (c) the dim mutation loses lam = 1: a small rectangle around it, plain and mutated
for t in e3_xm2 p2_D3_xm2 p3_D3_xm2 e8_xm2; do
  W $O/$t.json 0.9 1.1 0.1 --fit=-0.2,3 --h0=0.05 --tag=around1_$t
  W $O/$t.json 0.9 1.1 0.1 --fit=-0.2,3 --h0=0.05 --mutate=dim --tag=around1_mutated_$t
done
python3 - <<'PY'
import json, sys
J = '/home/sprite/outac23b/checks/controls.jsonl'
R = {}
for l in open(J):
    r = json.loads(l); R[r['tag']] = r
bad = 0
def exp(tag, want):
    global bad
    r = R.get(tag)
    ok = r is not None and r['count'] == want
    bad += not ok
    print('%-34s count %s expected %d  %s' % (tag, r and r['count'], want, 'ok' if ok else 'FAIL'))
exp('plain_e3', 1); exp('plant_inside_e3', 3); exp('plant_outside_e3', 1)
exp('plant_inside_p2D3', 4); exp('plant_outside_p2D3', 2); exp('plant_inside_p3D3', 5)
for t in ('e3_xm2', 'p2_D3_xm2', 'p3_D3_xm2', 'e8_xm2'):
    exp('around1_' + t, 1); exp('around1_mutated_' + t, 0)
print('controls fail: %d' % bad)
sys.exit(1 if bad else 0)
PY
echo "exit code $?"
