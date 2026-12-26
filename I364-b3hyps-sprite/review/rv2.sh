#!/usr/bin/env bash
cd ~/outhypsrev/work/run
ARGS="--M=3 --box=data/A_M_box_M3_1e-10.json --flow=j1_close_M3_flow_0.00855.json --eps=j1_close_M3_eps.json --vref=kframe_V_ref_M3.json --chi=chi_M3_u0.00855.json --chirec=b7_M3_adj_M3_0.00855.json --path=b7_M3_path_far.json --rho=exact --sigma=ball --kappa=1.0001 --lo=99 --hi=104 --step=0.01"
nice -n 10 ~/venv/bin/python b7_M3_check.py b7 $ARGS --L=2.5691167776309738e-06,6.553351291074311e-06 --out=mine_rv3_old_fine.json > ~/outhypsrev/rv3_old_fine.log 2>&1 &
nice -n 10 ~/venv/bin/python b7_M3_check.py b7 $ARGS --L=1.6809261282697664e-06,4.490458942792042e-06 --out=mine_rv3_tail_fine.json > ~/outhypsrev/rv3_tail_fine.log 2>&1 &
nice -n 10 ~/venv/bin/python b7_M3_check.py b7 $ARGS --L=1.5492760315503003e-06,4.132396254140571e-06 --out=mine_rv3_flowonly_fine.json > ~/outhypsrev/rv3_flowonly_fine.log 2>&1 &
wait
