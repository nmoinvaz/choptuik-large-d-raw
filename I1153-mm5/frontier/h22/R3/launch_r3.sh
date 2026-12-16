#!/bin/bash
# launch_r3.sh : t5 m404 step 3, both replans side by side. DRY=1 prints the commands. Each starts from the walk's npz of its point.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; PJO=${PJO:-$HOME/Source/i1274-scratch/pjo_d.sh}
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
FLAGS="--threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30 --replan --replan_all --tol_step 1e-32 --hmax 0.05"
for W in 49 50; do
  n=$((W+1)); TAG=$($T tag $n)r
  SRC=$(ls $H/W$W/nh*_M320.npz 2>/dev/null | grep -v ckpt)
  [ "$(echo "$SRC" | wc -l)" -eq 1 ] && [ -n "$SRC" ] || { echo "W$W: state files: '$SRC'"; exit 2; }
  mkdir -p $H/R3/W${W}r
  CMD="NICE=10 bash $PJO $H/R3/run_W${W}r.out $SRC $H/R3/W${W}r --tag $TAG $FLAGS"
  echo "$(date -u '+%F %T') $CMD" | tee -a $H/R3/commands.txt
  [ -n "$DRY" ] && continue
  (cd $H/R3 && NICE=10 nohup bash $PJO $H/R3/run_W${W}r.out $SRC $H/R3/W${W}r --tag $TAG $FLAGS > $H/R3/launch_W${W}r.err 2>&1 &)
done
