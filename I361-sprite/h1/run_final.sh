cd ~/w361m/solver/proof
run() { name=$1; shift; ( ulimit -v 5000000; nice -n 10 "$@" > ~/out361m/final_$name.log 2>&1; echo "$name exit $?" >> ~/out361m/final_exit_codes.txt ); }
P=~/venv/bin/python
F=~/out361m/dump/F17.json
run exact_check $P route3_super.py --exact_check $F 340 700 17
run exact_check_notune $P route3_super.py --exact_check $F 340 700 17 --mutate=ex_notune
run exact_check_plainfit $P route3_super.py --exact_check $F 340 700 17 --mutate=ex_plainfit
run peak $P route3_super.py --peak $F
run h1scan $P route3_super.py --h1scan $F 99 25 50 100
run crude_consts $P route3_super.py --crude_consts
run crude_check $P route3_super.py --crude_check 340 700 61
for m in crude_notune crude_gam crude_t1 crude_lam; do
  run crude_check_$m $P route3_super.py --crude_check 340 700 31 --mutate=$m
done
run exact_main $P route3_super.py --exact 420 2200 151 data/route3_h1_exact.csv 10 20
run crude_main $P route3_super.py --crude 151 data/route3_h1_exact.csv data/route3_h1_crude.csv
run exact_cmp $P route3_super.py --exact_cmp data/route3_h1_exact.csv ~/out361m/exactB3.csv
