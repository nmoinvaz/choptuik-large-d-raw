#!/bin/bash
ulimit -v 7000000
rm -f mut2_summary.log
for m in centre hsign horizon divisor tail jac state tsign; do
  nice -n 10 ~/venv/bin/python -u ~/w89a/solver/factored_s/join2_krawczyk.py --check --mutate=$m --state=z50_ks320.json --bits=1500 --digits=180 > mut2_$m.log 2>&1
  echo "$m exit $?" >> mut2_summary.log
done
