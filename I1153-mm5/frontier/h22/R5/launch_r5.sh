#!/bin/bash
# launch_r5.sh N : t5 m454 (R5, m408's R4 recipe), one valley-only replan of point N (66 = W65, 67 = W66) at tol_step 1e-30, no --replan_all.
# Starts from the walk's npz of W(N-1) (the kept-plan run, left as it is); the output goes to h22/W(N-1)_r5, beside it. DRY=1 prints the command.
N=${1:?point n (66 or 67)}; W=$((N-1))
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; PJO=${PJO:-$HOME/Source/i1274-scratch/pjo_d.sh}
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
FLAGS="--threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30 --replan --tol_step 1e-30 --hmax 0.05"
TAG=$($T tag $N)r
SRC=$(ls $H/W$W/nh*_M320.npz 2>/dev/null | grep -v ckpt)
[ "$(echo "$SRC" | wc -l)" -eq 1 ] && [ -n "$SRC" ] || { echo "W$W: state files: '$SRC'"; exit 2; }
mkdir -p $H/W${W}_r5
CMD="NICE=10 bash $PJO $H/R5/run_W${W}r.out $SRC $H/W${W}_r5 --tag $TAG $FLAGS"
echo "$(date -u '+%F %T') $CMD" | tee -a $H/R5/commands.txt
[ -n "$DRY" ] && exit 0
(cd $H/R5 && NICE=10 nohup bash $PJO $H/R5/run_W${W}r.out $SRC $H/W${W}_r5 --tag $TAG $FLAGS > $H/R5/launch_W${W}r.err 2>&1 &)
