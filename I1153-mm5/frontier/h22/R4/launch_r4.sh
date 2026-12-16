#!/bin/bash
# launch_r4.sh : t5 m408 step 2, both valley-only replans side by side at tol_step 1e-30 (no --replan_all). DRY=1 prints the commands.
# Each starts from the walk's npz of its point.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; PJO=${PJO:-$HOME/Source/i1274-scratch/pjo_d.sh}
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
FLAGS="--threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30 --replan --tol_step 1e-30 --hmax 0.05"
for W in 51 52; do
  n=$((W+1)); TAG=$($T tag $n)r
  SRC=$(ls $H/W$W/nh*_M320.npz 2>/dev/null | grep -v ckpt)
  [ "$(echo "$SRC" | wc -l)" -eq 1 ] && [ -n "$SRC" ] || { echo "W$W: state files: '$SRC'"; exit 2; }
  mkdir -p $H/R4/W${W}r
  CMD="NICE=10 bash $PJO $H/R4/run_W${W}r.out $SRC $H/R4/W${W}r --tag $TAG $FLAGS"
  echo "$(date -u '+%F %T') $CMD" | tee -a $H/R4/commands.txt
  [ -n "$DRY" ] && continue
  (cd $H/R4 && NICE=10 nohup bash $PJO $H/R4/run_W${W}r.out $SRC $H/R4/W${W}r --tag $TAG $FLAGS > $H/R4/launch_W${W}r.err 2>&1 &)
done
