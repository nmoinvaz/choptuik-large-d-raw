#!/bin/bash
# Re-runs every quick check once and records command, exit code and the deciding lines (REPORT.md quotes this file).
source ~/venv/bin/activate
cd ~/w1201b
O=~/out1201b; S=$O/scripts
run() { local tag=$1; shift; echo "### $tag"; echo "\$ $*"; "$@" > /tmp/fc_out.txt 2>&1; local rc=$?; echo "exit $rc"; cat /tmp/fc_out.txt | sed -n "${LINES_SEL:-1,400p}" ; echo; }
export LINES_SEL='1,400p'
run "R1 table: sprite mode byte-identical" cmp $O/tables/delta_table_sprite.csv $O/inputs/I1200-sprite/results/delta_table.csv
run "R1 part2 real on the report's table vs the report's real_C.json (windows 0.05, 0.1)" python $S/compare_real.py $O/R1/real_C_sprite.json $O/inputs/I1200-sprite/results/p2/real_C.json
run "R1 control: same comparison against the report's swap mutant (must exit 1)" python $S/compare_real.py $O/R1/real_C_sprite.json $O/inputs/I1200-sprite/results/p2/real_C_mut_swap.json
run "R3 blind, mm5 rerun fits (primary)" python $S/blind_bars.py $O/R3/blind_mm5.json $O/R3/blind_mm5_shift.json
run "R3 blind, the report's fits (12-05)" python $S/blind_bars.py $O/R3/blind_report.json $O/R3/blind_report_shift.json
run "R4 controls: swap and noerr" python $S/controls_check.py $O/R4/added
run "R4 control of the check: swap file replaced by the unmutated real_C (must exit 1)" python $S/controls_check.py $O/pilot/ctrlmut
run "R5 verdict-flip controls B1" python $S/flip_check.py $O/R5 $O/R4/added
run "Independent mpmath recomputation (registered tolerances, then the post hoc rounding floor)" python $S/indep_check.py $O/tables/delta_table_added.csv $O/R4/added/real_C.json 0.05
run "Addendum T2 truncation table" python $S/trunc_table.py $O/R7
