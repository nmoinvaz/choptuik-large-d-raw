# common settings of the #1326L runs
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326m/bin/python
T=/home/nathan/Source/choptuik-1326L/solver/inner_stokes/third_zero.py
R=/home/nathan/Source/out-1326L/run
# M = 5 numerics of the search: r1 equals the 256-bit order-30 value to 7 digits at the fourth zero (known/z2_m5_p160)
N5="--M=5 --rho=0.12 --prec=160 --num_tol=1e-27 --num_n=24"
