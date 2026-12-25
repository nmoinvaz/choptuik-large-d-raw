#!/bin/bash
# planted runs of c_change_89.py on the author's records: D 1000 plain, then the controls small, noloop, noexp at D 300
R=/home/nathan/Source/rawpush.361s2rerun/I89-macm3; O=/home/nathan/Source/out-89rev
cd /home/nathan/Source/choptuik-89rev/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
run() { tag=$1; D=$2; shift 2; nice -n 10 /home/nathan/Source/venv-1326m/bin/python c_change_89.py $R/centre/e_$D.json.gz $R/box/$D/interval_0_of_1.json $R/nkp/c_$D.json --planted "$@" > $O/logs/cchg_${tag}.log 2>&1; echo "$tag exit $?" >> $O/logs/cchg_planted_status.log; }
run planted_1000 1000
run planted_300_small 300 --mutate=small
run planted_300_noloop 300 --mutate=noloop
run planted_300_noexp 300 --mutate=noexp
echo done >> $O/logs/cchg_planted_status.log
