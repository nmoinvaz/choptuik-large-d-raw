source $(dirname $0)/lib.sh
LG=solver/lit_gaps; H=hp/data/delta_published_compare.csv
t eeg_gap_shape . 0 $PY $LG/eeg_gap_shape.py $H
t eeg_gap_shape_step . 0 $PY $LG/eeg_gap_shape.py $H --mutate=step
t free_field_cheb24 . 0 $PY $LG/free_field_cheb.py --N=24
t free_field_cheb40 . 0 $PY $LG/free_field_cheb.py --N=40
t free_field_cheb24_planted . 0 $PY $LG/free_field_cheb.py --N=24 --mutate=planted
t nlo_condition . 0 $PY $LG/nlo_condition_check.py
t nlo_condition_drop3 . 0 $PY $LG/nlo_condition_check.py --mutate=drop3
t eeg_consistency . 0 $PY $LG/eeg_consistency.py
t eeg_consistency_norm . 1 $PY $LG/eeg_consistency.py --mutate=norm
t cheb_branch_tail . 0 $PY $LG/cheb_branch_tail.py
t cheb_branch_tail_formula . 1 $PY $LG/cheb_branch_tail.py --mutate=formula
C=solver/factored_s/connection
t gauss_b0 $C 0 $PY gauss_b0.py
t gauss_b0_controls $C 0 $PY gauss_b0.py --controls
t b0_real_planted $C 0 $PY b0_real.py --planted
t b0_real_planted_binom $C 1 $PY b0_real.py --planted --mutate=binom
t mm_toy hp 0 $PY mode_matched.py toy
t mm_toy_shift hp 1 $PY mode_matched.py toy --mutate=shift
t mmb_selftest hp 0 $PY mode_matched_bracket.py selftest
t mmb_selftest_shift hp 1 $PY mode_matched_bracket.py selftest --mutate=shift
