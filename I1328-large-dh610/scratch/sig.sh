cd ~/Source/choptuik-1328d; B=~/Source/out-1328d/bench; L=~/Source/out-1328d/log
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g() { nice -n 10 ~/Source/venv-1326n/bin/python solver/rt/gundlach_sigma.py "$1" --k=$2 --out=$L/$3.csv > $L/$3.log 2>&1; echo "rc $? $(date -u +%T)" >> $L/$3.log; }
nice -n 10 ~/Source/out-1328d/bin/rtshoot-t newton $B/n100_L0.7.rts $B/n100_L0.7_step.rts --prec=q --weak=80 --iter=1 --plan_tol=1e-42 --kt=50 --kc=90 --ks=270 --cut=1e-300 --dirs=$L/dirs_L0.7_100.csv > $L/dirs_L0.7_100.log 2>&1
g $B/g100_A/jump_s_D100.0000.npz 7,13,31,3 gundlach_sigma_100
g $B/g1000/jump_s_D1000.0000.npz 3,13,31 gundlach_sigma_1000
