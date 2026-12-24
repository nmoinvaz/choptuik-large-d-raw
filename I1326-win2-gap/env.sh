export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY=C:/Users/nathan/Source/venv-t177/Scripts/python.exe
SRC=D:/choptuik-gapcount/solver/inner_stokes
OUT=D:/choptuik-gapcount-out
REF=D:/choptuik-gapcount-ref/I1326-mm5/zeros7/final/full
TUNE="--M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20"
