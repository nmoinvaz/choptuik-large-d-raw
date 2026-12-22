#!/bin/bash
ulimit -v 7500000
cd ~/out89a
CSV=/home/sprite/w89a/solver/factored_s/join2_krawczyk.csv
rm -f $CSV
S="--state=z50_ks320_K620.json --K=620 --KF=620 --bits=1700 --digits=210 --iters=1"
P=~/w89a/solver/factored_s/join2_krawczyk.py
nice -n 10 ~/venv/bin/python -u $P --certify $S --r=1e-200 --csv=$CSV > final_cert_r200.log 2>&1; echo "cert r200 exit $?" >> runA_summary.log
nice -n 10 ~/venv/bin/python -u $P --certify $S --r=1e-30 --csv=$CSV > final_cert_r30.log 2>&1; echo "cert r30 exit $?" >> runA_summary.log
nice -n 10 ~/venv/bin/python -u $P --certify $S --r=1e-200 --mutate=box --csv=$CSV > final_cert_box.log 2>&1; echo "cert box exit $?" >> runA_summary.log
nice -n 10 ~/venv/bin/python -u $P --certify --state=z50_ks320_K620.json --K=620 --KF=620 --bits=850 --digits=210 --iters=1 --r=1e-200 --csv=$CSV > final_cert_half.log 2>&1; echo "cert half exit $?" >> runA_summary.log
