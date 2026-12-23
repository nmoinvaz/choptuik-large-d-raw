#!/bin/bash
# second solution's walk, release_ls from the guess with harmonic 3 split off (no held jump). usage: walk3.sh OUTDIR THREADS CAP_SECONDS STATES D...
{
set -u
O=$1; T=$2; END=$(( $(date +%s) + $3 )); ST=$4; shift 4
HP=$HOME/Source/choptuik-1326m/hp; PY=$HOME/Source/venv-1326m/bin/python; IN=$HOME/Source/in-1326m/inputs/second.json
SW=$HP/second_walk.py
KMAX=${KMAX:-21}; HARMS=$(seq -s, 3 2 $KMAX); JACBY=$(seq -s, 9 2 $KMAX | sed 's/\([0-9]*\)/\1:qq/g')
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
say "start walk3 threads $T commit $C points $* states $ST"
for D in "$@"; do
  P=$O/D$D; mkdir -p $P; DF=$($PY -c "print(f'{$D:.4f}')")
  PYTHONPATH=$HP nice -n 19 $PY $SW $IN $P/guess.npz --D=$D --states=$ST --deg=${DEG:-5} --plain=1 >> $O/run.log 2>&1 || { say "STOP: no start at D $D"; exit 2; }
  $PY - <<PYEOF
import sys; sys.path.insert(0,"$HP")
import math, numpy as np
from octo_corrector import load_o, save_o
z,m=load_o("$P/guess.npz"); m["ks"]=max(m["ks"], 500, math.ceil(2*($D-2))+20); save_o("$P/guess.npz", z, m); print("ks", m["ks"])
PYEOF
  say "D $D: release start"
  timeout $(left) nice -n 19 $PY -u form_s.py release_ls $P/guess.npz $P --harm $HARMS --kmax $KMAX --it_in 12 --jac qd --jac_by $JACBY \
    --res od --tol 1e-30 --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C --settle 1 --allow_unraw > $P/rls.log 2>&1
  for h in ${HARMS//,/ }; do grep -qE "^  h$h outer .*: released" $P/rls.log || { say "STOP: harmonic $h is not released at D $D"; exit 2; }; done
  ST=$ST,$P/release_ls_h${KMAX}_D$DF.npz; say "D $D: every harmonic released; state $P/release_ls_h${KMAX}_D$DF.npz"
  echo "$ST" > $O/states.txt
done
say "end: all points solved"
exit
}
