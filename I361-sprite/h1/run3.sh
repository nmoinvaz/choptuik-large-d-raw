cd ~/w361m/solver/proof
run() { name=$1; shift; ( ulimit -v 4500000; nice -n 10 "$@" > ~/out361m/$name.log 2>&1; echo "$name exit $?" >> ~/out361m/exit_codes3.txt ); }
run crude_check ~/venv/bin/python route3_super.py --crude_check 340 700 61
for m in crude_notune crude_gam crude_t1 crude_lam; do
  run crude_check_$m ~/venv/bin/python route3_super.py --crude_check 340 700 31 --mutate=$m
done
