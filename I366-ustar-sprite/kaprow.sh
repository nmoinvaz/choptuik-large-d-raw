#!/bin/zsh
# usage: kaprow.sh u kappa c [rp] [L0] : flow sum (K_f) of a path with another kappa and c; the (H8) data are those of kappa = 0.3 (an estimate of the sum only)
u=$1; k=$2; c=$3; rp=${4:-0.142}; L0=${5:-79}
cd ~/w366x/solver/proof
O=$HOME/out366x/kap; mkdir -p $O
Zp=$(~/venv/bin/python -c "import math;print(f'{0.002/math.cos($k)+2e-8:.7f}')")
START=$O/start_k${k}_rp$rp.json
nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=$k --Z=$Zp --rp=$rp --n0exp=$L0 --box=1.2e-9,1.2e-9 --rhoW=1e6 --json=$START > $O/start_k$k.log 2>&1
a=$(~/venv/bin/python -c "import math;print(math.pi/2+$k)")
r1=$(~/venv/bin/python -c "import math;print($u*math.exp(-$c*(math.pi/2+$k)))")
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --rp=$rp --kappa=$k --ustar=$u --c=$c --r1=$r1 --L0=$L0 --json=$O/b5_path_k${k}_u${u}_c$c.json > $O/consts_k${k}_u${u}_c$c.log 2>&1 || { echo "consts k=$k u=$u c=$c FAILED" >> $O/done.txt; exit 1; }
nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --kappa=$k --c=$c --L0=$L0 --b5=$O/b5_path_k${k}_u${u}_c$c.json --start=$START --json=$O/flow_k${k}_u${u}_c$c.json > $O/flow_k${k}_u${u}_c$c.log 2>&1
echo "flow k=$k u=$u c=$c exit $? $(grep 'x_Phi sum' $O/flow_k${k}_u${u}_c$c.log | cut -c1-80)" >> $O/done.txt
