#!/bin/bash
# m463: F(z65r; D_j), D_j = D66 + j 2^-20, j = -20..20, on W66r's stored plan, beside m455. One evaluation at a time, 4 threads, nice 10
# (jobm3.sh), worktree choptuik-1274m. Order: pipe (z65r at its own D, own plan: must read 1.380e-28), pmut (its control), chk66 (z66 through this
# path, must be bit for bit m462's k0), g_z (j = 0), then j = -1, +1, -2, +2, ... Stops when a rule says so.
F=$HOME/Source/raw-1274/I1274-mm5/m463_z65r
S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python
V66=$S/m462_vectors
V65=$S/m463_vectors
export HPDIR=$HOME/Source/choptuik-1274m/hp
last() { $PY -B -I -c "import json; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; print(r['name'], r['n_nonfinite'], r['F'], r['plan_sha'], r['seg6_len'])"; }
run() {
  echo "$1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  bash $S/jobm3.sh $F/chk_$1.log $F/dscan63.py eval $1
  grep -q "^EVAL $1:" $F/chk_$1.log || { echo "$1 FAILED, no EVAL line $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 2; }
  set -- $1 $(last)
  [ "$2" = "$1" ] && [ "$3" = 0 ] || { echo "STOP: $1 has non-finite entries or the wrong row ($*) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 5; }
  echo "$1 done $(date -u '+%H:%M:%S') |F| $4 plan $5 seg6 $6" >> $F/eval.log
}
stop() { echo "STOP: $2 $(date -u '+%H:%M:%S')" >> $F/eval.log; exit $1; }
run pipe
$PY -B -I -c "import json,sys; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; sys.exit(0 if r['name']=='pipe' and abs(r['F']/1.380e-28-1)<2e-3 and r['own_plan'] else 3)"
[ $? = 0 ] || stop 3 "pipeline check: pipe does not read 1.380e-28 within 2e-3"
run pmut
$PY -B -I -c "import json,sys; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; sys.exit(0 if r['name']=='pmut' and abs(r['F']/1.380e-28-1)>2e-3 and not r['own_plan'] else 3)"
[ $? = 0 ] || stop 3 "pipeline control: pmut reads 1.380e-28 on W66r's plan, so the plan override did nothing"
run chk66
$PY -B -I -c "
import numpy as np, sys
a=np.load('$V65/chk66.npz'); b=np.load('$V66/k0.npz')
sys.exit(0 if np.array_equal(a['fh'],b['fh']) and np.array_equal(a['fl'],b['fl']) else 6)"
[ $? = 0 ] || stop 6 "chk66 is not bit for bit m462's k0"
run g_z
for j in $(seq 1 20); do run g_m$j; run g_p$j; done
$PY -B -I -c "
import json,sys
R=[json.loads(l) for l in open('$F/evals.jsonl')]
P={r['plan_sha'] for r in R if not r['own_plan']}; L={r['seg6_len'] for r in R if not r['own_plan']}
sys.exit(0 if len(P)==1 and L=={4237} else 7)"
[ $? = 0 ] || stop 7 "the evaluations on W66r's plan do not share one plan hash and the valley length 4237"
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
