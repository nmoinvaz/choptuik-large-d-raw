#!/bin/bash
# step 3 control diagnosis (#373): (a) #91's profile against a fresh dump from the hp state, (b) F of the mapped state at
# every commit of solver/rt that touched the map. Run from a checkout of nmoinvaz/choptuik-large-d with the raw clone beside it.
set -u
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
D=$(dirname "$(readlink -f "$0")")
R91=$HOME/Source/choptuik-large-d-raw-373/I91-mac
T=$(mktemp -d)
cp $HOME/Source/choptuik-large-d/hp/data/states/up2_D20.0437.npz $T/
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 $PY solver/rt/gg_to_rt.py profile $T/up2_D20.0437.npz $T/prof.npz 64
$PY - $T/prof.npz $R91/profiles/gg_D20.0437_M32_Ng64.npz <<'P'
import sys, numpy as np
a, b = (np.load(f, allow_pickle=True) for f in sys.argv[1:3])
print("profile redump vs #91:", {k: float(np.abs(a[k] - b[k]).max()) for k in "pmac"}, "Delta", float(a["Delta"] - b["Delta"]))
P
for c in 7713351a 9118c301 73dd6b32 bb4612d6 a99b2f5c origin/wip/i91 HEAD; do
  n=$(echo $c | tr / _); mkdir -p $T/$n; git archive $c solver/rt solver/dss.py | tar -x -C $T/$n
  echo "== $c"
  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 $PY -I $D/fcheck.py $T/$n 2>&1 | grep -v rt_model | cut -c1-200
done
