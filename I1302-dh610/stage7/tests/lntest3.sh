cd /tmp && mkdir lastnode_test3 && cd lastnode_test3 || exit 1
export HP_DIR=$HOME/Source/t5-1302s6/hp OPENBLAS_NUM_THREADS=1
W=$HOME/Source/raw-1302/I1302-dh610/stage6/walk; PY="nice -n 10 $HOME/Source/venv-prab-L/bin/python -u"
for x in 0.99375 0.992; do for w in 160s6_D3.005906 158s6_D3.005969 156s6_D3.006031; do
( $PY /tmp/last_node.py $W/w${w}_M384.npz n${w%%s6*}_$x.npz --x $x --threads 4 --allow_unraw > n${w%%s6*}_$x.out 2>&1; echo "$x ${w%%s6*} rc $?" ) &
done; done; wait
D0=$(python3 -c "
import csv; from decimal import Decimal as D, getcontext; getcontext().prec=50
y={int(r['W']):D(r['Delta']) for r in csv.DictReader(open('$W/points.csv'))}; print(3*y[160]-3*y[158]+y[156])")
for x in 0.99375 0.992; do for s in par sec; do
 P2="--prev2 n156_$x.npz"; [ $s = sec ] && P2=""
 ( $PY $HP_DIR/i1153/pilot.py n160_$x.npz /tmp/lastnode_test3 --D 3.00584375 --Delta0 $D0 --threads 5 --it_max 0 --tag ${s}_$x --prev n158_$x.npz $P2 --allow_unraw > ${s}_$x.out 2>&1; echo "start $s $x: $(grep -o 'state 0: |F| [0-9.e+-]*' ${s}_$x.out | head -1)" ) &
done; done; wait; echo done
