#!/bin/zsh
source VENV/bin/activate
while ps -eo cmd | grep -q "[c]hain1.sh"; do sleep 5; done
cd REVIEW_OUT/scratch
R=REVIEW_OUT/runs
# true values at the two box corners
for t in rplus rminus; do
  nice -n 10 python bounds_test.py $R/my_series_$t.json $R/true_values_$t.json > $R/bounds_test_$t.log 2>&1
done
# bounds at the centre (point build) and as used on the first box
nice -n 10 python bounds_test.py $R/my_series_rc.json $R/true_values_rc.json > $R/bounds_test_rc.log 2>&1
nice -n 10 python probe.py > /dev/null 2>&1
nice -n 10 python probe_box.py > $R/probe_box.log 2>&1
python bounds_check.py $R/code_internal.json > $R/bounds_check_baseline.log 2>&1; echo "exit $?" >> $R/bounds_check_baseline.log
python bounds_check.py $R/code_internal_box.json > $R/bounds_check_box.log 2>&1; echo "exit $?" >> $R/bounds_check_box.log
# bounds of the mutated code against the truth (control: the check must fail)
for spec in "E=1/10" "M=1/10" "L=1/10" "delta=1/10" "n=1/10" "JN=1/10" "R=99/100" "B=1/10"; do
  tag=$(echo $spec | tr '=/' '__')
  MODULE=REVIEW_OUT/mut/enclose_mut.py MYMUT="$spec" OUT=$R/code_internal_mut_$tag.json nice -n 10 python probe.py > /dev/null 2>&1
  python bounds_check.py $R/code_internal_mut_$tag.json > $R/bounds_check_mut_$tag.log 2>&1; echo "exit $?" >> $R/bounds_check_mut_$tag.log
done
# nested rounds
./rounds.sh
# full selftest, plant baseline with exit codes
cd REVIEW_CHECKOUT
nice -n 10 python solver/proof/implosion_r_enclose.py selftest > $R/selftest_full.log 2>&1; echo "exit $?" >> $R/selftest_full.log
nice -n 10 python solver/proof/implosion_r_enclose.py enclose --center $R/centre.json --plant 1.0790 --displace 3e-11 --box 1e-10 > $R/enclose_plant2.log 2>&1; echo "exit $?" >> $R/enclose_plant2.log
nice -n 10 python solver/proof/implosion_r_enclose.py enclose --center $R/centre.json --displace 3e-11 --box 1e-10 > $R/enclose_displace.log 2>&1; echo "exit $?" >> $R/enclose_displace.log
echo chain2 done
