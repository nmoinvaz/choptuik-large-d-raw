#!/bin/bash
# #1115 R3, part b: after r3.sh's refined roots end. A root cut off by r3.sh's 9000 s cap is rerun from its last
# robust bracket (cap 6 h). Then the extra-step roots (it 2) in (root - 0.003, root + 0.003) around the refined
# root, widened once to (0.03, 0.17) if refused (exit 2); cap 6 h each, two at once, one thread each.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3/r3
PY=$HOME/Source/venv-macm3-1058b/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 D18_DIR=$W
cd $W || exit 2
D=$R/r3b_driver.log
echo "r3b start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $D
while kill -0 67044 2>/dev/null || kill -0 67045 2>/dev/null; do sleep 60; done
echo "refined roots ended $(date -u '+%F %T')" >> $D
job() { local name=$1 c=$2; shift 2; echo "start $(date -u '+%F %T') $*" > $R/$name.log
        nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' "$c" "$@" >> $R/$name.log 2>&1
        local e=$?; echo "exit $e $(date -u '+%F %T')" >> $R/$name.log; return $e; }
# the robust bracket of a root record file, or its final det-linear root: "lo hi" / "root"
br() { $PY - "$1" "$2" <<'PYEOF'
import json, sys
recs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
fin = [r for r in recs if r.get("kind") == "root" or "status" in r]
if sys.argv[2] == "root":
    print(repr(fin[-1]["lam_lin"]) if fin and fin[-1].get("lam_lin") is not None else "none"); sys.exit()
ev = sorted([r for r in recs if "lam" in r and r.get("robust")], key=lambda r: r["lam"])
s0 = ev[0]["sign"]
lo = max(r["lam"] for r in ev if r["sign"] == s0)
hi = min(r["lam"] for r in ev if r["sign"] != s0 and r["lam"] > lo)
print(repr(lo), repr(hi))
PYEOF
}
for t in r2 ch; do
  if grep -q "^root:" $R/root_${t}_ref.log; then echo "$t ref: finished in r3.sh" >> $D; continue; fi
  set -- $(br $R/root_${t}_ref.jsonl bracket)
  echo "$t ref: cut off; rerun in its robust bracket ($1, $2)" >> $D
  ( job root_${t}_ref2 21600 $PY -u i1101_weakdir.py root $R/${t}ref_it1.npy $1 $2 $R/root_${t}_ref2.jsonl --tol=1e-6 --b12=rust --b12_threads=1 ) &
done
wait
cp $R/hold/* $R/
for t in r2 ch; do
  f=$R/root_${t}_ref2.jsonl; [ -f $f ] || f=$R/root_${t}_ref.jsonl
  x=$(br $f root); echo "$t ref root $x (from $(basename $f))" >> $D
  [ "$x" = none ] && { echo "$t: no refined root, no extra-step root" >> $D; continue; }
  lo=$($PY -c "print(repr($x - 0.003))"); hi=$($PY -c "print(repr($x + 0.003))")
  ( job root_${t}_more_b 21600 $PY -u i1101_weakdir.py root $R/${t}ref_it2.npy $lo $hi $R/root_${t}_more_b.jsonl --tol=1e-6 --b12=rust --b12_threads=1
    if [ $? -eq 2 ]; then echo "$t more: refused in ($lo, $hi); widened to (0.03, 0.17)" >> $D
      job root_${t}_more_wide 21600 $PY -u i1101_weakdir.py root $R/${t}ref_it2.npy 0.03 0.17 $R/root_${t}_more_wide.jsonl --tol=1e-6 --b12=rust --b12_threads=1; fi ) &
done
wait
echo "r3b done $(date -u '+%F %T')" >> $D
exit 0
}
