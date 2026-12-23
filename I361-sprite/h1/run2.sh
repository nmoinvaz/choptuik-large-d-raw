cd ~/w361m/solver/proof
run() { name=$1; shift; ( ulimit -v 4500000; nice -n 10 "$@" > ~/out361m/$name.log 2>&1; echo "$name exit $?" >> ~/out361m/exit_codes.txt ); }
F=~/out361m/dump/F17.json
run exact_check ~/venv/bin/python route3_super.py --exact_check $F 340 700 17
run exact_check_notune ~/venv/bin/python route3_super.py --exact_check $F 340 700 17 --mutate=ex_notune
run exact_check_plainfit ~/venv/bin/python route3_super.py --exact_check $F 340 700 17 --mutate=ex_plainfit
run peak ~/venv/bin/python route3_super.py --peak $F
run h1scan ~/venv/bin/python route3_super.py --h1scan $F 99 25 50 100
run crude_check ~/venv/bin/python route3_super.py --crude_check 340 700 61
for m in crude_notune crude_gam crude_t1 crude_lam; do
  run crude_check_$m ~/venv/bin/python route3_super.py --crude_check 340 700 31 --mutate=$m
done
run l0window ~/venv/bin/python route3_super.py --l0window 99 21,41,61,81,99 1,1.5,2,3
