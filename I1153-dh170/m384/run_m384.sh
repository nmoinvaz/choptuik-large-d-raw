#!/bin/bash
# #1153: M 384 half steps, D 3.021 then 3.020 (t5's order, 2026-12-09), dh610's m319 recipe at 8 threads. Run as:
#   systemd-run --user --unit=i1153m384 -p RuntimeMaxSec=36000 -p MemoryMax=26G -p MemorySwapMax=0 bash <this file>
# Stop rule 1: call 1 of a D that does not cut |F| by 10x stops the unit (watcher below).
set -u
O=$HOME/Source/choptuik-large-d-raw/I1153-dh170/m384
I=$O/inputs
W=$HOME/Source/choptuik-1153-m384
PY=$W/.venv/bin/python3
REFS=$HOME/Source/choptuik-large-d-raw-push
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 OPENBLAS_NUM_THREADS=1
cd $W/hp || exit 1
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift active" >> $O/run.log; exit 7; }
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.log; }
say "start, rev $(git rev-parse --short=8 HEAD); $($PY -c 'import hpkernel, multidouble; print("hpkernel", hpkernel.__file__, hpkernel.isa(), "multidouble", multidouble.isa())')"
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O $I/z1_D3.0220.npz $I/z2_D3.0240.npz $I/z3_D3.0260.npz 3.021 \
    --tag m384s_$mu --threads 8 --mutate $mu --refs $REFS > $O/m384s_${mu}_build.out 2>&1
  rc=$?
  say "control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { say "control $mu did not exit 1: stop"; exit 5; }
done
nice -n 10 $PY -u i1153/march_rn.py $O $I/z1_D3.0220.npz $I/z2_D3.0240.npz $I/z3_D3.0260.npz 3.021 3.020 \
  --tag m384 --threads 8 --k3 1.25e6 --margin_min 2.8e-4 --refs $REFS >> $O/run.out 2>&1 &
MP=$!
say "march pid $MP"
chk=""
while kill -0 $MP 2>/dev/null; do
  sleep 60
  for d in 3.0210 3.0200; do
    case "$chk" in *$d*) continue;; esac
    f=$O/m384_D${d}_M384.jsonl
    [ -f $f ] || continue
    r=$($PY -I -c "
import json,sys
rows=[json.loads(l) for l in open('$f') if l.strip()]
if len(rows)>=2: print(rows[0]['F'], rows[1]['F'], rows[0]['F']/rows[1]['F'])
")
    [ -n "$r" ] || continue
    chk="$chk $d"
    say "D $d call 1: F0 F1 cut = $r"
    if $PY -I -c "import sys; sys.exit(0 if float('$r'.split()[2]) >= 10 else 1)"; then say "D $d: cut >= 10, continue"; else
      say "D $d: cut below 10: STOP (rule 1)"; echo "D $d call 1 cut $r below 10 ($(date -u '+%F %H:%M') UTC)" > $O/stop_rule1.txt
      systemctl --user stop i1153m384; exit 6; fi
  done
done
wait $MP; rc=$?
say "march rc $rc"
echo $rc > $O/run.rc
