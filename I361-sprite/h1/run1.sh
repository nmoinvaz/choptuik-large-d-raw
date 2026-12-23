cd ~/w361m/solver/proof
run() { name=$1; shift; ( ulimit -v 4500000; nice -n 10 "$@" > ~/out361m/$name.log 2>&1; echo "$name exit $?" >> ~/out361m/exit_codes.txt ); }
run crude_main ~/venv/bin/python route3_super.py --crude 151 data/route3_h1_exact.csv data/route3_h1_crude.csv
