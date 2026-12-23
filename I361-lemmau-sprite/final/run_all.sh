#!/bin/bash
# runs every command of the review once, with its exit code, from solver/proof
cd ~/w361v/solver/proof
OUT=~/out361v/final
PY=~/venv/bin/python
run() { name=$1; shift; ( ulimit -v 4500000; nice -n 10 "$@" > $OUT/$name.log 2>&1 ); echo "$name exit $?" >> $OUT/exitcodes.txt; }
: > $OUT/exitcodes.txt
run exact61 $PY lemmau_second.py --exact 61 1000 2600 $OUT/ex_J1000.csv
run exact41_J2000 $PY lemmau_second.py --exact 41 2000 2600 $OUT/ex_J2000.csv
run gates $PY lemmau_second.py --gates $OUT/ex_J1000.npz 61
run gates_noGX $PY lemmau_second.py --gates $OUT/ex_J1000.npz 61 --mutate=noGX
run consts $PY lemmau_second.py --consts
run consts_noGX $PY lemmau_second.py --consts --mutate=noGX
run closing42 $PY lemmau_second.py --closing 4.2
run closing40 $PY lemmau_second.py --closing 4.0
run closing_theta1 $PY lemmau_second.py --closing 4.2 --mutate=theta1
run closing_pair_half $PY lemmau_second.py --closing 4.2 --mutate=pair_half
run closing_kappa_half $PY lemmau_second.py --closing 4.2 --mutate=kappa_half
run psi_identity $PY lemmau_second.py --psi_identity
run physical_K9_J300 $PY lemmau_second.py --physical ~/out361v/amp9/sigF_w1.0000_K9_J300.json $OUT/ex_J1000.csv
run physical_phys_off $PY lemmau_second.py --physical ~/out361v/amp9/sigF_w1.0000_K9_J300.json $OUT/ex_J1000.csv --mutate=phys_off
echo done >> $OUT/exitcodes.txt
