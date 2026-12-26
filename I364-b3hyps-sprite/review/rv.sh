#!/usr/bin/env bash
cd ~/outhypsrev/work/run
ARGS="--M=3 --box=data/A_M_box_M3_1e-10.json --flow=j1_close_M3_flow_0.00855.json --eps=j1_close_M3_eps.json --vref=kframe_V_ref_M3.json --chi=chi_M3_u0.00855.json --chirec=b7_M3_adj_M3_0.00855.json --path=b7_M3_path_far.json --rho=exact --sigma=ball --kappa=1.0001"
nice -n 10 ~/venv/bin/python b3_chain_check.py rvb7 --rec=b7_M3_result_Tustar.json --out=mine_rv3_stored.json -- $ARGS > ~/outhypsrev/rv3_stored.log 2>&1 &
nice -n 10 ~/venv/bin/python b7_M3_check.py b7 $ARGS --L=1.68e-6,4.49e-6 --out=mine_rv3_newL.json > ~/outhypsrev/rv3_newL.log 2>&1 &
wait
