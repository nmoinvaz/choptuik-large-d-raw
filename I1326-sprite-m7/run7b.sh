export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/slope7; PY=~/venv/bin/python; cd ~/w1326slope/solver/proof || exit 1
P0=$(cat $O/start.txt)
echo "forecast: at radius 0.10 the harmonic step falls below 1e-9 within 4 H steps (0.12: 3e-6 and rising), zero within 1e-4 of (3.6685821, 1.0976853)" > $O/forecast_b.txt
z() { nice -n 12 $PY -u m7_zero_mp.py run --M=7 --p=$P0 --rho=$2 --modes=$3 --max_iters=12 --out=$O/zero7_$1.json --log=$O/zero7_$1.log > $O/zero7_$1.out 2>&1; echo "zero $1 $? $(date -u +%H:%M:%S)" >> $O/exits_b.txt; }
z r010 0.10 auto & z r010n 0.10 nest & z r009 0.09 auto & wait
echo done >> $O/exits_b.txt
