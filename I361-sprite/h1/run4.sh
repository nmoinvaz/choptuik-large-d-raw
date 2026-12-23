cd ~/w361m/solver/proof
run() { name=$1; shift; ( ulimit -v 5000000; nice -n 10 "$@" > ~/out361m/$name.log 2>&1; echo "$name exit $?" >> ~/out361m/exit_codes4.txt ); }
run exact_main ~/venv/bin/python route3_super.py --exact 420 2200 151 data/route3_h1_exact.csv 10 20
run crude_main ~/venv/bin/python route3_super.py --crude 151 data/route3_h1_exact.csv data/route3_h1_crude.csv
run l0window ~/venv/bin/python route3_super.py --l0window 99 21,41,61,81,99 1,1.5,2,3
