#!/bin/bash
# re-runs every control with its exit code; output in controls_summary.log
source /home/sprite/venv/bin/activate
cd /home/sprite/wac22/solver/harmony/brownian
O=/home/sprite/outac22
R3=$O/sweep300/sweep_D.jsonl; R2=$O/sweep210/sweep_D.jsonl; R1=$O/sweep130/sweep_D.jsonl
run() { echo "\$ $*"; "$@" 2>&1 | cut -c1-230; echo "exit ${PIPESTATUS[0]}"; echo; }
{
run python check_alpha3.py $O/acc1/sweep_D_130.jsonl $O/acc1/sweep_D_210.jsonl
run python check_alpha3.py $O/acc1/sweep_D_130.jsonl $O/acc1/sweep_D_210.jsonl --mutate=digit
run python cmp_sweeps.py $R1 $O/sweep130c9/sweep_D.jsonl --tol=1e-34
run python cmp_sweeps.py $R1 $O/sweep130c9/sweep_D.jsonl --tol=1e-34 --mutate=shift
run python cmp_sweeps.py $R1 $R2 --tol=1e-34
run python cmp_sweeps.py $R2 $R3 --tol=1e-45
run python cmp_sweeps.py $O/pilot_raw/sweep_D.jsonl $R1 --tol=3e-35
run python fit_dinf.py --data=$R1 --realistic
run python fit_dinf.py --data=$R1 --realistic --mutate=a2
run python sp_bvp2.py 3 130 14.75 28 2 --planted-only
run python sp_bvp2.py 3 130 14.75 28 2 --planted-only --mutate=geom
run python radius.py --real=$R1:1e-34 --Dmin=20 --rho=0.31 --tol=0.03 --Kplanted=24,30 --Kreal=24 --csigma=1e-34 $O/circ05/circ_AB.jsonl
run python radius.py --real=$R1:1e-34 --Dmin=20 --rho=0.31 --tol=0.03 --Kplanted=24,30 --mutate=radius --csigma=1e-34 $O/circ05/circ_AB.jsonl
run python radius.py --real=$R3:1e-82,$R2:1e-49,$R1:1e-34 --Dmin=5 --rho=0.10 --tol=0.10 --Kplanted=26,28 --Kreal=26
} > $O/final/controls_summary.log 2>&1
