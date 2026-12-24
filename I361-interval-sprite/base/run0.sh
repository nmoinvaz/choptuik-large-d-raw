cd ~/w361x/solver/proof
B=~/out361x/base
nice -n 10 ~/venv/bin/python route3_super.py --crude_cache 351 $B/crude351.pkl > $B/crude.log 2>&1
nice -n 10 ~/venv/bin/python route3_super.py --exact_fast 99 2910 $B/crude351.pkl $B/exf99_2910.pkl > $B/exf.log 2>&1
