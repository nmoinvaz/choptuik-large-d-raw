cd /tmp/lastnode_test3 || exit 1
export HP_DIR=$HOME/Source/t5-1302s6/hp OPENBLAS_NUM_THREADS=1
PY="nice -n 10 $HOME/Source/venv-prab-L/bin/python -u"
D0=1.9936585085604296426309088966228949100191228917145
for x in 0.99375 0.992; do for s in par sec; do
 P2="--prev2 n156_$x.npz"; [ $s = sec ] && P2=""
 ( $PY $HP_DIR/i1153/pilot.py n160_$x.npz /tmp/lastnode_test3 --D 3.00584375 --Delta0 $D0 --threads 5 --it_max 0 --tag ${s}_$x --prev n158_$x.npz $P2 --allow_unraw > ${s}_$x.log2 2>&1; echo "start $s $x: $(grep -o 'state 0: |F| [0-9.e+-]*.*steps' ${s}_$x.log2 | head -1)" ) &
done; done; wait; echo done
