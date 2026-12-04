#!/bin/bash
# #1098 ladder, the k* stage (the last stage of ladder_point2.sh and ladder_tail.sh): err_resid, the first-order bound
# on Delta at kfree k* (KSTAR, 15 by default), is gain(k*) x the k* system's |F| at h<k*>'s release. The tail's tol
# 1e-48 does not make it small: D 622 released h15 at |F| 3.41e-51 with gain 1.05e28, a bound of 3.6e-23. So:
#   1. kstar_gain.py: the gain at kfreeze k* at the tail's final state (its highest release_ls_h<k>_D<D>.npz);
#   2. when gain x F(k*) > 1e-27: the k* system re-converged from the h<k*> state by release_ls --harm k* --kmax KM,
#      KM the final state's harmonic, qq, od, tol 1e-62, into OUT. Its target is the tail's own system at h<k*>'s
#      release: p1's harmonics k*+2..KM held at the h<k*> state's values. These are zero on a tail from an M 32 h13
#      state, where --kmax k* (v1) gave the same system, and the fitted values on a patched tail (patch_held2.py),
#      where --kmax k* zeroed them: D 20000's k* stage then started at |F| 2.4e-12 against the tail's 3.6e-58 and
#      moved Delta by +6.1e-20, h17..h21's truncation (v2, 2026-11-30). The re-converge must start at the tail's |F|
#      (within 100x), or the stage stops with exit 6 and kstar.json keeps the bound before;
#   3. kstar_summary.py: OUT/kstar.json with the bound before and after (gain x F_after + |the move of Delta|), which
#      ladder_record.py --kstar_json reads
# v4: the re-converge's cap is KSTAR_CAP (200h by default; v3's 3 h ended D 10000's, whose target step alone took 1.9 h,
# once hold_timeouts.sh had quit on an earlier "job rc" line), and a finished gain.log is reused on a restart.
# v5: h<k*>'s record is its release record or, when release_ls ended it at its Delta floor ("not released": D 50000's h15,
# done false with ddelta_floor; v4 stopped with exit 4, "no release record of h15"), that floor record: kstar_summary.py v2,
# whose f_before() the guard below calls too.
# The final and h<k*> states are matched by name (release_ls_h<k>_D<D>.npz, nothing after D): a Newton-Krylov
# release writes its preconditioner beside each state as _pc.npz, which sorted last and failed D 10000's k* (v3).
#
#     [KSTAR=15] [KSTAR_CAP=200h] kstar_stage.sh TAILDIR OUT THREADS
{
TD=$1; O=$2; T=$3; K=${KSTAR:-15}
HP=${HP:-$HOME/Source/choptuik-fastmul6/hp}
SITE=${SITE:-$HOME/Source/fastmul6-site}
PY=${PY:-$HOME/venv-314/bin/python}
EXTRA=${EXTRA:-}
IC=${INNER_CHORD:-0}
COMMIT=${COMMIT:-$(git -C $HP rev-parse --short=8 HEAD 2>/dev/null || echo unknown)}
TOOLS=$(cd "$(dirname "$0")" && pwd)
[ -s "$TD/release_ls.jsonl" ] && [ -n "$T" ] || { echo "usage: kstar_stage.sh TAILDIR OUT THREADS"; exit 1; }
mkdir -p $O
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
FIN=$(ls $TD/release_ls_h*_D*.npz | grep -E '/release_ls_h[0-9]+_D[0-9.]+\.npz$' | awk -F_h '{split($NF, a, "_"); print a[1], $0}' | sort -n | tail -1 | cut -d' ' -f2)
RK=$(ls $TD/release_ls_h${K}_D*.npz | grep -E '/release_ls_h[0-9]+_D[0-9.]+\.npz$' | head -1)
KM=$(basename "$FIN" | sed -E 's/^release_ls_h([0-9]+)_.*/\1/')
[ -s "$FIN" ] && [ -s "$RK" ] && [ "$KM" -ge "$K" ] 2>/dev/null || exit 2
echo "k* $K: final state $(basename $FIN), h$K state $(basename $RK), kmax $KM ($(date -u +%H:%M:%S))" > $O/run.log
if ! grep -q "^gain_qd " $O/gain.log 2>/dev/null; then
  PYTHONPATH=$SITE:$HP nice -n 10 $PY -u $TOOLS/kstar_gain.py $FIN --kfreeze $K --threads $T > $O/gain.log 2>&1 || exit 3
else
  echo "gain from the earlier gain.log ($(date -u +%H:%M:%S))" >> $O/run.log
fi
G=$(grep -oE "^gain_qd [0-9.e+-]+" $O/gain.log | awk '{print $2}')
[ -n "$G" ] || exit 3
PYTHONPATH=$SITE:$HP $PY $TOOLS/kstar_summary.py $TD/release_ls.jsonl $K $G $O/kstar.json >> $O/run.log 2>&1 || exit 4
if $PY -c "import json, sys; sys.exit(0 if json.load(open('$O/kstar.json'))['bound_before'] > 1e-27 else 1)"; then
  cd $HP || exit 1
  nice -n 10 timeout ${KSTAR_CAP:-200h} $PY -u form_s.py release_ls $RK $O --harm $K --kmax $KM --jac qq --res od --tol 1e-62 \
    --tol_h 1e-50 --ddelta 1e-40 --threads $T --outer 4 --inner_chord $IC --commit $COMMIT $EXTRA > $O/rls.log 2>&1
  echo "reconv rc $? $(date -u +%H:%M:%S)" >> $O/run.log
  $PY - $TD/release_ls.jsonl $O/release_ls.jsonl $K $TOOLS >> $O/run.log 2>&1 <<'PYEOF' || exit 6
import json, sys
sys.path.insert(0, sys.argv[4])
from kstar_summary import f_before
rec = lambda p: [json.loads(x) for x in open(p) if x.strip()]
fb = f_before(rec(sys.argv[1]), int(sys.argv[3]))[0]
f0 = rec(sys.argv[2])[0]["F"]
ok = f0 <= 100 * fb
print(f"k* system check: the re-converge starts at |F| {f0:.3e}, the tail's h{sys.argv[3]} record is at {fb:.3e}: "
      + ("the same system" if ok else "a different system (exit 6; kstar.json keeps the bound before)"))
sys.exit(0 if ok else 1)
PYEOF
  PYTHONPATH=$SITE:$HP $PY $TOOLS/kstar_summary.py $TD/release_ls.jsonl $K $G $O/kstar.json $O/release_ls.jsonl $RK \
    >> $O/run.log 2>&1 || exit 5
else
  echo "bound at k* within 1e-27: no re-converge ($(date -u +%H:%M:%S))" >> $O/run.log
fi
exit
}
