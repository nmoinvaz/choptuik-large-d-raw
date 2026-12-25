#!/bin/bash
cd ~/w360everyrev/solver/inner_conv
R=~/rawclone/raw/I360-everyM-dh610; O=~/out360everyrev/rerun; SEL=~/rawclone/raw/I360-macm3/m9/newton_p3_320.json
P() { nice -n 10 ~/venv/bin/python every_m_compare.py "$@"; }
for m in shift sign swap transcribe; do for w in old box; do P $w --centres $R/fine --csv_in $R/fine/nk_cut_second_fine.csv --mutate $m > $O/mut_${w}_$m.log 2>&1; echo "$w $m exit $? : $(tail -1 $O/mut_${w}_$m.log)"; done; done
for m in plant m7 shift sign; do P m9 --centre $R/fine/centre_M9.json --selection $SEL --mutate $m > $O/mut_m9_$m.log 2>&1; echo "m9 $m exit $? : $(tail -1 $O/mut_m9_$m.log)"; done
P programs --mutate shift > $O/mut_programs_shift.log 2>&1; echo "programs shift exit $? : $(tail -1 $O/mut_programs_shift.log)"
P programs --first_log $R/logs/cut1c_nk_point.log --second_json $R/fine/centre_M9_verify.json --mutate shift > $O/mut_programs_m9_shift.log 2>&1; echo "programs m9 shift exit $?: $(tail -1 $O/mut_programs_m9_shift.log)"
