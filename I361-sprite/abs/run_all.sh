#!/bin/bash
# the final pass: every command of the note, logs in ~/out361h, exit codes in exit_codes.txt
cd ~/w361h/solver/proof
F=~/out361g/tables_K13_J800_d75.json; F17=~/out361g/tables_K17_J300_d75.json
P="nice -n 10 $HOME/venv/bin/python -I route3_abs.py"
O=~/out361h
: > $O/exit_codes.txt
run() { name=$1; shift; ( ulimit -v 4500000; eval "$@" > $O/$name.log 2>&1 ); echo "$name $?" >> $O/exit_codes.txt; }
run lemmas "$P --lemmas $F"
run lemmas_mut_a2 "$P --lemmas $F --mutate=abs_a2"
run check "$P --check $F $F17"
for m in abs_noE abs_gsmall abs_eps abs_Bsmall abs_plant; do run check_mut_$m "$P --check $F $F17 --mutate=$m"; done
run rmax "$P --rmax $F17"
run rmax_mut_sigma "$P --rmax $F17 --mutate=abs_sigma"
run forecast_m13 "$P --forecast $F $F17 --m0=13 --nmax=99 --csv=data/route3_abs.csv"
run forecast_m17 "$P --forecast $F17 --m0=17 --nmax=99"
run closure "$P --closure $F --m0=13 --nmax=99"
run closure_m17 "$P --closure $F17 --m0=17 --nmax=99"
run loss "$P --loss $F17"
run planted "$P --planted"
run planted_mut "$P --planted --mutate=abs_nolog"
run pole "$P --pole $F $F17"
run pole_mut "$P --pole $F $F17 --mutate=abs_sbar"
