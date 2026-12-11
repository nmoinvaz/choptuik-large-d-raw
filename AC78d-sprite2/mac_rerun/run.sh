#!/bin/bash
# Mac rerun of ac78d's checks; from solver/matter of the review worktree
S=SCRATCH
R=$S/r78d; PY=VENV/bin/python
export PATH=VENV/bin:$PATH FCS_RAW=$S/raw78 ECSWITCHY=1.1234
O=SPRITE_OUT
cd $S/w78d/solver/matter || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run res_controls 0 ./fluid_css_b_resonance_controls.sh $R/controls_resonance
grep -c "exit .* OK" $R/controls_resonance/controls.log >> $R/summary.txt
run k0fit_real 0 $PY fluid_css_b_k0fit.py fit $O/stall/track_leg3_all.csv --kmin=0.0805
run stall_default 0 $PY fluid_css_b_stall.py reachmax $S/raw78/AC78c-sprite2/hB_cont/leg3f.jsonl
run stall_hmin 0 $PY fluid_css_b_stall.py reachmax $S/raw78/AC78c-sprite2/hB_cont/leg3f.jsonl --hmin=2e-6
run count_060_R2 0 env FCS_PREC=256 $PY fluid_css_counts_run.py Bleg3 0.0600 $S/raw78/AC78c-sprite2/hB_cont/sol_leg3/ec_k0.0600_za3e-3.json R2 $R/count_060_R2.csv --only=Y2
run count_070_R1 0 env FCS_PREC=512 $PY fluid_css_counts_run.py Bleg3 0.0700 $R/sol_in/b512/ec_k0.0700_za3e-3.json R1 $R/count_070_R1.csv --only=Y2
run count_070_R1_Y 0 env FCS_PREC=512 $PY fluid_css_counts_run.py Bleg3 0.0700 $R/sol_in/b512/ec_k0.0700_za3e-3.json R1 $R/count_070_R1_Y.csv --only=Y
run baseline_det 0 ./fluid_css_det_controls.sh $R/controls_det
echo "det MISMATCH lines: $(grep -c MISMATCH $R/controls_det/controls.log), runs $(grep -c "^===" $R/controls_det/controls.log)" >> $R/summary.txt
echo "done $(date -u +%H:%M)" >> $R/summary.txt
