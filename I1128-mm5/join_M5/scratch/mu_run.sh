cd /Users/nathan/Source/out-1128m/scratch
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 19 /Users/nathan/Source/venv-1128m/bin/python -B mucont.py "$@"
