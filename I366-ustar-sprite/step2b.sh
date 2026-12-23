#!/bin/zsh
# usage: step2b.sh tag u xi r1 L0 H8json [rp] : the rest of the chain, after step2.sh's records exist
tag=$1; u=$2; xi=$3; r1=$4; L0=$5; H8=$6; rp=${7:-0.142}
cd ~/w366x/solver/proof
O=$HOME/out366x/s2_$tag
while [ ! -f $O/b5_path.json ]; do sleep 5; done
D() { echo "$1 exit $2 $3" >> $O/done.txt }
FL=(--rp=$rp --ustar=$u --r1=$r1 --L0=$L0 --b5=$O/b5_path.json)
nice -n 10 ~/venv/bin/python b5_labelflow.py --ustar=$u --z1=0.0005 --dU=6 --box=1.2e-9 --rp=$rp --json=$O/labelflow.json > $O/labelflow.log 2>&1; D labelflow $?
nice -n 10 ~/venv/bin/python b7_adjoint.py adjoint --box=b7_box.json --xil=$xi --out=$O/b7_adjoint.json > $O/adjoint.log 2>&1; D adjoint $?
nice -n 10 ~/venv/bin/python n0_inner.py --M=1 --ustar=$u --out=$O/inner_M1.json > $O/inner.log 2>&1; D inner $?
while [ ! -f $O/rv_label.json ]; do sleep 5; done
nice -n 10 ~/venv/bin/python b5_path_review.py label --rp=$rp --ustar=$u --h=4 --numax=13 --labrec=$O/labelflow.json --rvlabel=$O/rv_label.json --json=$O/label.json --chain=$O/labelchain.json > $O/label.log 2>&1; D label $?
while [ ! -f $O/rv_T.json ]; do sleep 5; done
nice -n 10 ~/venv/bin/python b5_path_review.py flow $FL[@] --start=$O/b5_start_Kf.json --h8=$H8 --rvflow=$O/rv_flow.json --rvT=$O/rv_T.json --json=$O/flow_Kf.json --chain=$O/flowchain_Kf.json > $O/flow_Kf.log 2>&1; D flow_Kf $?
nice -n 10 ~/venv/bin/python b5_path_review.py flow $FL[@] --box=1.01e-6,1e-6 --start=$O/b5_start_box.json --h8=$H8 --rvflow=$O/rv_flow.json --rvT=$O/rv_T.json --json=$O/flow_box.json --chain=$O/flowchain_box.json > $O/flow_box.log 2>&1; D flow_box $?
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$O/b5_path.json --label=$O/labelchain.json --ustar=$u --h8log=$H8 --flow=$O/flowchain_Kf.json --json=$O/jump_Kf.json > $O/jump_Kf.log 2>&1; D jump_Kf $?
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$O/b5_path.json --label=$O/labelchain.json --ustar=$u --h8log=$H8 --flow=$O/flowchain_box.json --json=$O/jump_box.json > $O/jump_box.log 2>&1; D jump_box $?
nice -n 10 ~/venv/bin/python b1_ustar_table.py b7 --lnmin=55 --rp=$rp --adj=$O/b7_adjoint.json --label=$O/labelchain.json --jump=$O/jump_Kf.json --ce_deriv=$O/jump_box.json --step=5 --json=$O/ift.json > $O/ift.log 2>&1; D ift $? "$(tail -n 1 $O/ift.log | cut -c1-200)"
