export PY=$HOME/Source/venv-1274/bin/python
export CODE=$HOME/Source/choptuik-1326y/solver/inner_stokes
export IN=$HOME/Source/in-1326y/I1326-sprite
export OUT=$HOME/Source/out-1326y
export N3="--M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20 --rho=0.12"
export N5="--M=5 --max_evals=30 --prec=128 --num_tol=1e-22 --num_n=20 --rho=0.12"
T() { $PY -B $CODE/third_zero.py "$@"; }
