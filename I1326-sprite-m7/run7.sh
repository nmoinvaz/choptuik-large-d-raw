export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/w1326slope/solver/proof || exit 1
PY=~/venv/bin/python; O=~/slope7
nice -n 12 $PY -u m7_zero_mp.py run --M=7 --p=$(cat $O/start.txt) --modes=auto --max_iters=9 --out=$O/zero7.json --log=$O/zero7.log > $O/zero7.out 2>&1
echo "zero $? $(date -u +%H:%M:%S)" >> $O/exits.txt
p=$($PY -c "import json; d=json.load(open('$O/zero7.json')); print(','.join(d['history'][-1]['p_out']))")
cd ../inner_pert
nice -n 12 $PY -u first_order_mp.py point --M=7 --p=$p --rho=0.12 --out=$O/slope_r012.json > $O/slope_r012.log 2>&1 & a=$!
nice -n 12 $PY -u first_order_mp.py point --M=7 --p=$p --rho=0.10 --out=$O/slope_r010.json > $O/slope_r010.log 2>&1 & b=$!
wait $a; echo "slope012 $? $(date -u +%H:%M:%S)" >> $O/exits.txt; wait $b; echo "slope010 $? $(date -u +%H:%M:%S)" >> $O/exits.txt
echo done >> $O/exits.txt
