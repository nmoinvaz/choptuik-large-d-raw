#!/bin/zsh
# usage: rpscan.sh u rp : the flow sum (K_f) of the cheapest path at (u*, r_p): c from the geometry (margin 0.985, cell width 0.002), L0 = 79
u=$1; rp=$2
cd ~/w366x/solver/proof
O=$HOME/out366x/rps; mkdir -p $O
read c r1 <<< $(~/venv/bin/python - <<P
import sys, math
sys.path.insert(0,'.'); sys.argv=['x']
import b1_ustar_table as T
c, r1 = T.best_c($u, $rp**2, 0.3, 0.985)
print(f"{c:.5f} {r1:.7f}")
P
)
START=$O/start_rp$rp.json
[ -f $START ] || nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=$rp --n0exp=79 --box=1.2e-9,1.2e-9 --rhoW=1e6 --json=$START > $O/start_rp$rp.log 2>&1
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --width=0.002 --rp=$rp --ustar=$u --r1=$r1 --L0=79 --json=$O/b5_path_u${u}_rp$rp.json > $O/consts_u${u}_rp$rp.log 2>&1 || { echo "u=$u rp=$rp consts FAILED" >> $O/done.txt; exit 1; }
nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --r1=$r1 --L0=79 --b5=$O/b5_path_u${u}_rp$rp.json --start=$START --json=$O/flow_u${u}_rp$rp.json > $O/flow_u${u}_rp$rp.log 2>&1
echo "u=$u rp=$rp c=$c r1=$r1 exit $? $(grep 'x_Phi sum' $O/flow_u${u}_rp$rp.log | cut -c1-40) $(grep -m1 'R_Phi' $O/consts_u${u}_rp$rp.log | cut -c1-60)" >> $O/done.txt
