#!/bin/bash
ulimit -v 7500000
cd ~/out89a
rm -f runB_summary.log
S="--state=z50_ks320_K620.json --K=620 --bits=1700 --digits=210"
P=~/w89a/solver/factored_s/join2_krawczyk.py
nice -n 10 ~/venv/bin/python -u $P --check $S > final_check.log 2>&1; echo "check exit $?" >> runB_summary.log
for m in centre hsign horizon divisor tail jac state tsign; do
  nice -n 10 ~/venv/bin/python -u $P --check $S --mutate=$m > final_mut_$m.log 2>&1; echo "mutate $m exit $?" >> runB_summary.log
done
