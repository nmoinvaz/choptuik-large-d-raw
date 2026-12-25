# the two states of 9 at D 200, each at J 200 with its own a, then the upper one re-expanded at the lower one's a
source ~/Source/out-1326n9/nenv.sh; W=$N/s/j9; mkdir -p $W
run() { $PY ladder_n.py from $1 $W/$2.in --M=17 --J=$3 $4 && $PY ladder_n.py solve $W/$2.in $W/$2.npz 200 && $PY ladder_n.py residual $W/$2.npz; date -u; }
AD=$($PY -c "import numpy; print(float(numpy.load('$N/s/fix9/s9_D200_M17_J130.npz')['a']))")
AU=$($PY -c "import numpy; print(float(numpy.load('$N/s/up9/s9_D200_M17_J130.npz')['a']))")
echo "a below $AU, a above $AD"
run $N/s/up9/s9_D200_M17_J130.npz up_J180 180
run $N/s/fix9/s9_D200_M17_J130.npz down_J180 180
run $W/up_J180.npz up_ad_J180 180 --a=$AD
run $W/down_J180.npz down_au_J180 180 --a=$AU
echo DONE
