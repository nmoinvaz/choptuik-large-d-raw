# J tests of the rows of 9 at high D (a .01516, from above), then the second a of solution 5 at D 74
source ~/Source/out-1326n9/nenv.sh; W=$N/s/jt9; mkdir -p $W
run() { $PY ladder_n.py from $1 $W/$2.in --M=$3 --J=$4 $6 && $PY ladder_n.py solve $W/$2.in $W/$2.npz $5 && $PY ladder_n.py residual $W/$2.npz; date -u; }
for d in 250 1000 100000; do run $N/s/down9/s9_D${d}_M17_J130.npz D${d}_J180 17 180 $d; done
A=$($PY -c "import numpy; print(1.15*float(numpy.load('$N/s/acc/s5_D74_M29_J160.npz')['a']))")
run $N/s/acc/s5_D74_M29_J160.npz s5_a$A 29 190 74 --a=$A
echo DONE
