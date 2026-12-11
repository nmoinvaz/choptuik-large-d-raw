#!/usr/bin/env bash
# Reproduces the logs quoted in REPORT.md. Run from ~/wac75 with ~/venv active; one process at a time except the counts.
set -u
cd ~/wac75
I=solver/harmony/implosion; N=solver/harmony/nlw; O=~/outac75
nice -n 10 python3 -I $N/nlw_checks.py check --fast > $O/nlw_check_fast.log 2>&1; echo "exit $?" >> $O/nlw_check_fast.log
for m in coef sign; do nice -n 10 python3 -I $N/nlw_checks.py check --fast --mutate=$m > $O/nlw_check_fast_mut_$m.log 2>&1; echo "exit $?" >> $O/nlw_check_fast_mut_$m.log; done
nice -n 10 python3 -I $I/euler_radial_derive.py > $O/derive_run2.log 2>&1; echo "exit $?" >> $O/derive_run2.log
for m in mode alpha r; do nice -n 10 python3 -I $I/euler_radial_derive.py --mutate=$m > $O/derive_mut_$m.log 2>&1; echo "exit $?" >> $O/derive_mut_$m.log; done
nice -n 10 python3 -I $I/euler_radial_checks.py check > $O/radial_check_clean.log 2>&1; echo "exit $?" >> $O/radial_check_clean.log
for m in coupling lamshift sign; do nice -n 10 python3 -I $I/euler_radial_checks.py check --mutate=$m > $O/radial_check_$m.log 2>&1; echo "exit $?" >> $O/radial_check_$m.log; done
nice -n 10 python3 -I $I/euler_radial_checks.py selftest > $O/radial_selftest.log 2>&1; echo "exit $?" >> $O/radial_selftest.log
nice -n 10 python3 -I $I/euler_radial_checks.py check --n 5 > $O/radial_check_n5.log 2>&1; echo "exit $?" >> $O/radial_check_n5.log
# counts: contour 1 = [0.02, 6] x [-6, 6]; contour 2 = [0.1, 10] x [-10, 10]; resolution 1 = K 60, xi_m 0.5; resolution 2 = K 80, xi_m 0.6.
# At most 4 processes at once: one group of four per profile index n.
R1="--K 60 --xi_m 0.5 --xi_c 0.2 --delta 0.04 --frac 0.2 --prec 240"
R2="--K 80 --xi_m 0.6 --xi_c 0.25 --delta 0.03 --frac 0.15 --prec 300"
for n in 3 5; do
  pre=radial_count_; [ $n = 5 ] && pre=radial_count_n5_
  nice -n 10 python3 -I $I/euler_radial_checks.py count --n $n --re0 0.02 --re1 6 --im 6 --h 0.2 $R1 > $O/${pre}c1_r1.json &
  nice -n 10 python3 -I $I/euler_radial_checks.py count --n $n --re0 0.02 --re1 6 --im 6 --h 0.2 $R2 > $O/${pre}c1_r2.json &
  nice -n 10 python3 -I $I/euler_radial_checks.py count --n $n --re0 0.1 --re1 10 --im 10 --h 0.2 $R1 > $O/${pre}c2_r1.json &
  nice -n 10 python3 -I $I/euler_radial_checks.py count --n $n --re0 0.1 --re1 10 --im 10 --h 0.2 $R2 > $O/${pre}c2_r2.json &
  wait
done
# extra counts (n = 3): the box that reaches Re lam = -0.5 and a larger box
nice -n 10 python3 -I $I/euler_radial_checks.py count --re0 -0.5 --re1 6 --im 6 --h 0.2 $R1 > $O/radial_count_neg_r1.json &
nice -n 10 python3 -I $I/euler_radial_checks.py count --re0 0.02 --re1 14 --im 14 --h 0.2 $R1 > $O/radial_count_big_r1.json &
wait
