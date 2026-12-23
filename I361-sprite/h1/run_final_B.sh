cd ~/w361m/solver/proof
( ulimit -v 4000000; nice -n 10 ~/venv/bin/python route3_super.py --exact 600 2600 151 ~/out361m/exactB3.csv 14 22 > ~/out361m/final_exactB3.log 2>&1; echo "exactB3 exit $?" >> ~/out361m/final_exit_codes.txt )
