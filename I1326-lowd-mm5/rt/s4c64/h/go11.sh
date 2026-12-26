# go11.sh START LOG THREADS [OPTIONS]: test 3 of --hold with a quad-double residual; a stage must reach steps under 1e-7 before a finer one
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh; a=$1 b=$2; shift 2
bash $T $PWD ../../rth4 $a $b 200 400 170 1e-5 --curve=1e-14 --tol=1e-7 --tau_c=1e-11 --pass=1e-7 --prec=q --dd=1 --plan_tol=1e-40 --kt=52 --noise=1e-12,1e-20,1e-24,1e-28,1e-32 "$@"
