# ascan.sh D STATE: the period at M 17 against J for several a
cd ~/Source/out-lowd; PY=~/Source/venv-1326k/bin/python; D=$1; P=$2; L=ascan_$D.log; N=$($PY -c "print(round($D-2,6))"); date -u +%T > $L; mkdir -p as
for A in 0.06 0.08 0.10 0.13 0.17; do for J in 400 600 800; do
 $PY reva.py $P as/in.txt 17 $J $A 150 && nice -n 8 ./bin_dd as/in.txt as/s_${D}_${A}_$J.txt $N 0 4 14 1e-7 > as/log_${D}_${A}_$J 2>&1; r=$?
 echo "D $D a $A J $J rc $r $($PY -c "import math; print('%.12f' % (2*math.pi/float(open('as/s_${D}_${A}_$J.txt').read().split()[3])))" 2>&1 | tail -1) steps $(grep -c '^it' as/log_${D}_${A}_$J) $(tail -1 as/log_${D}_${A}_$J | cut -c1-80)" >> $L
done; done; echo END >> $L
