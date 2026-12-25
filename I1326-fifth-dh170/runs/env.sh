# source me: the task's environment
W=/home/nathan/Source/choptuik-1326s5
O=/home/nathan/Source/out-1326s5
PY=/home/nathan/Source/venv-1326s5/bin/python
export PYTHONPATH=$W/hp:$W/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
run() { nice -n 12 $PY -u $W/hp/"$@"; }
