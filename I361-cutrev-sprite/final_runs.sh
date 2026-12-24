#!/bin/bash
# every command of the report with its exit code (logs/final_<name>.log, logs/final_exit.tsv)
O=~/out361cutrev; I=~/w361cutrev/solver/inner_conv; cd $I; T=$O/logs/final_exit.tsv; : > $T
run() { n=$1; shift; ( ulimit -v 3500000; nice -n 10 "$@" > $O/logs/final_$n.log 2>&1 ); c=$?; echo -e "$n\t$c\t$*" >> $T; }
P=~/venv/bin/python; S=$O/in/START_M11.npz
run table_against $P trunc_cut_table.py $O/tablelogs $O/my_trunc_cut.csv --against=data/theorem_A_frequencies.csv
run table_unit $P trunc_cut_table.py $O/tablelogs --against=data/theorem_A_frequencies.csv --mutate=unit
run zero_compare $P trunc_cut_zero_compare.py $O/centres/centre_M1.json $O/centres/centre_M3.json $O/centres/centre_M5.json $O/centres/centre_M7.json
run zero_conj $P trunc_cut_zero_compare.py --mutate=conj $O/centres/centre_M5.json $O/centres/centre_M7.json
run propagator $P trunc_cut_propagator.py
run propagator_mut $P trunc_cut_propagator.py --mutate=ratio
run round_a $P merge_rounding_check.py $O/in/START_M9.npz inf 24 3 --Mc=9 --M2=15 --dL=10
run round_a_mut $P merge_rounding_check.py $O/in/START_M9.npz inf 24 3 --Mc=9 --M2=15 --dL=10 --mutate=gam
run round_b $P merge_rounding_check.py $O/in/START_M9.npz inf 24 3 --cut=9 --Mc=9 --M2=15 --dL=10
run round_c $P merge_rounding_check.py $O/in/D1000m3_3_70_1000.npz 1000 24 3 --Mc=3 --M2=15 --dL=30
run landing $P landing_check.py $O/in/inf130.json 41/1024 10 5 15
run landing_mut $P landing_check.py $O/in/inf130.json 41/1024 10 5 15 --mutate=land
run rounding2 $P rounding_check.py $O/in/inf130.json 41/1024 10 5 15
run check2 $P trunc_cut_check2.py $S
run check2_B_refc $P trunc_cut_check2.py $S --part=B --mutate=refc
run check2_B_refpi $P trunc_cut_check2.py $S --part=B --mutate=refpi
run check2_B_planted $P trunc_cut_check2.py $S --part=B --mutate=plantedtruth
run check2_A_bounds $P trunc_cut_check2.py $S --part=A --mutate=bounds
run check2_A_nopropref $P trunc_cut_check2.py $S --part=A --mutate=nopropref
run faults_nofault $P trunc_cut_faults2.py $S $O/faults2_nofault --only=pi_low,no_propagator --procs=2 --mutate=nofault
run check_old $P trunc_cut_check.py $O/in/START_M9.npz
