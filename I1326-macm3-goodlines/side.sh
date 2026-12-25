#!/bin/zsh
# the second solution's states beside the table run, into a scratch CSV
cd /Users/nathan/Source/choptuik-1326gl/choptuik-large-d/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/Users/nathan/Source/out-1326gl
grep -o '"I1326[^"]*npz"' ingoing_ray.py | tr -d '"' | while read p; do
  nice -n 10 /Users/nathan/Source/venv-1274/bin/python ingoing_ray.py state $O/rawtree/$p --name=second --src=$p --csv=$O/side.csv
  echo "exit $? $p"
done
date -u '+end %H:%M:%S UTC'
