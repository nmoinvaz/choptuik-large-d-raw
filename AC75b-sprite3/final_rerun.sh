#!/usr/bin/env bash
# Reproduces the logs quoted in REPORT.md (as run once; the counts are launched by count_job.sh from count_jobs.txt, 4 at a time).
# Run from ~/wac75b with ~/venv active; at most 4 processes at once.
set -u
cd ~/wac75b; source ~/venv/bin/activate
I=solver/harmony/implosion; O=~/outac75b
nice -n 10 python3 -I $I/euler_radial_derive.py > $O/step1_derive.log 2>&1; echo "exit $?" >> $O/step1_derive.log
nice -n 10 python3 -I $I/euler_nonradial_derive.py > $O/nonradial_derive_clean.log 2>&1; echo "exit $?" >> $O/nonradial_derive_clean.log
for m in L coupling boost; do nice -n 10 python3 -I $I/euler_nonradial_derive.py --mutate=$m > $O/nonradial_derive_mut_$m.log 2>&1; echo "exit $?" >> $O/nonradial_derive_mut_$m.log; done
nice -n 10 python3 -I $I/euler_nonradial_checks.py check > $O/nonradial_check_clean.log 2>&1; echo "exit $?" >> $O/nonradial_check_clean.log
for m in L coupling lamshift; do nice -n 10 python3 -I $I/euler_nonradial_checks.py check --mutate=$m > $O/nonradial_check_mut_$m.log 2>&1; echo "exit $?" >> $O/nonradial_check_mut_$m.log; done
nice -n 10 python3 -I $I/euler_nonradial_checks.py selftest > $O/nonradial_selftest.log 2>&1; echo "exit $?" >> $O/nonradial_selftest.log
nice -n 10 python3 -I $I/euler_nonradial_checks.py vorticity > $O/nonradial_vorticity.log 2>&1; echo "exit $?" >> $O/nonradial_vorticity.log
for l in 1 2 3; do nice -n 10 python3 -I $I/euler_nonradial_checks.py scan --ell $l --lo -0.5 --hi 6 --step 0.05 > $O/nonradial_scan_l$l.json 2> $O/nonradial_scan_l$l.err; echo "exit $?" >> $O/nonradial_scan_l$l.err; done
# counts: contour 1 = [0.02, 6] x [-6, 6], contour 2 = [0.1, 10] x [-10, 10]; resolution 1 = K 60 / xi_m 0.5, resolution 2 = K 80 / xi_m 0.6
cd $O && cat count_jobs.txt | xargs -P 4 -L 1 ./count_job.sh
# the diagnostics of amendment 2 (scratch scripts in ~/outac75b/scripts, each one process):
S=$O/scripts
nice -n 10 python3 -I $S/locate_zeros.py 2 0.02 6.02 0 6 0.2 > $O/locate_l2_a.log 2>&1
nice -n 10 python3 -I $S/locate_zeros.py 3 0.02 6.02 0 6 0.2 > $O/locate_l3_a.log 2>&1
nice -n 10 python3 -I $S/complex_roots.py 2 0.6808 0.1192 > $O/complex_root_l2.log 2>&1
for spec in "3 0.5238566 0.2269374" "4 0.3588568 0.3176724" "5 0.1892638 0.4040532" "6 0.0170878 0.4890843" "7 -0.1565292 0.5736888" "8 -0.3309719 0.6581478"; do nice -n 10 python3 -I $S/complex_roots.py $spec; done > $O/complex_roots_l3to8.log 2>&1
nice -n 10 python3 -I $S/track_L.py > $O/track_L.log 2>&1
nice -n 10 python3 -I $S/track_pair_large_L.py > $O/track_pair_large_L.log 2>&1
nice -n 10 python3 -I $S/rk_vc_check.py > $O/rk_vc_check.log 2>&1
nice -n 10 python3 -I $S/rk_sonic_check.py > $O/rk_sonic_check.log 2>&1
nice -n 10 python3 -I $S/sensitivity_to_r.py > $O/sensitivity_to_r.log 2>&1
nice -n 10 python3 -I $S/roots_two_res.py > $O/roots_two_res.log 2>&1
# counts of the extra boxes, l = 4..16: cat count_jobs2.txt count_jobs3.txt | xargs -P 4 -L 1 ./count_job.sh   (run from ~/outac75b)
