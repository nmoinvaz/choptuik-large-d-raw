#!/bin/zsh
# usage: fullrow.sh u c xi [rp] [L0] [h8] : every piece of the chain at one u*, in sequence (one process at a time)
u=$1; c=$2; xi=$3; rp=${4:-0.142}; L0=${5:-79}; H8=${6:-b8m_h8_K4_L73.89_d0_1e7_zb0.0092.json}
cd ~/w366x/solver/proof
O=$HOME/out366x/tab; R=$O/rows; J=$O/jump
r1=$(~/venv/bin/python -c "import math;print($u*math.exp(-$c*(math.pi/2+0.3)))")
START=$O/rec/b5_bounds_k0.3_Z0.0020936_L${L0}_Kf_rp$rp.json; STARTB=$O/rec/b5_bounds_k0.3_Z0.0020936_L${L0}_box_rp$rp.json
[ -f $START ] || nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=$rp --n0exp=$L0 --box=1.2e-9,1.2e-9 --rhoW=1e6 --json=$START > /dev/null 2>&1
[ -f $STARTB ] || nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=$rp --n0exp=$L0 --box=1.01e-6,1e-6 --rhoW=1e6 --json=$STARTB > /dev/null 2>&1
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --width=0.002 --rp=$rp --ustar=$u --c=$c --r1=$r1 --L0=$L0 --json=$O/consts/b5_path_u$u.json > $O/consts/path_u$u.log 2>&1 || { echo "consts u=$u exit 1" >> $R/done.txt; exit 1; }
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --real --rp=$rp --ustar=$u --L0=$L0 --json=$O/consts/b5_real_u$u.json > $O/consts/real_u$u.log 2>&1
nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --c=$c --L0=$L0 --b5=$O/consts/b5_path_u$u.json --start=$START --json=$R/flow_u$u.json --chain=$R/flowchain_u$u.json > $R/flow_u$u.log 2>&1
echo "flow u=$u exit $?" >> $R/done.txt
nice -n 10 ~/venv/bin/python b5_labelflow.py --ustar=$u --z1=0.0005 --dU=6 --box=1.2e-9 --rp=$rp --json=$O/lab/labelflow_u$u.json > $O/lab/labelflow_u$u.log 2>&1
echo "labelflow u=$u exit $?" >> $O/lab/done.txt
nice -n 10 ~/venv/bin/python b5_path_review.py label --ustar=$u --rp=$rp --h=4 --numax=13 --labrec=$O/lab/labelflow_u$u.json --json=$R/label_u$u.json --chain=$R/labelchain_u$u.json > $R/label_u$u.log 2>&1
echo "label u=$u exit $?" >> $R/done.txt
nice -n 10 ~/venv/bin/python b7_adjoint.py adjoint --box=b7_box.json --xil=$xi --out=$O/adj/b7_adjoint_u$u.json > $O/adj/adj_u$u.log 2>&1
echo "adjoint u=$u xi=$xi exit $?" >> $O/adj/done.txt
nice -n 10 ~/venv/bin/python n0_inner.py --M=1 --ustar=$u --out=$O/inner/inner_M1_u$u.json > $O/inner/inner_u$u.log 2>&1
nice -n 10 ~/venv/bin/python b1_ustar_table.py j1 --ustar=$u --rp=$rp --label=$O/lab/labelflow_u$u.json --b5=$O/consts/b5_real_u$u.json --z1file=$O/inner/inner_M1_u$u.json --lnn=$L0 --lnns=$L0,90,100 --h2json=$O/j1/j1_h2_u$u.json > $O/j1/j1_u$u.log 2>&1
echo "j1 u=$u exit $?" >> $O/j1/done.txt
nice -n 10 ~/venv/bin/python b1_ustar_table.py jscan --ustar=$u --label=$O/lab/labelflow_u$u.json --b5=$O/consts/b5_real_u$u.json --h2=$O/j1/j1_h2_u$u.json --json=$O/j1/jscan_u$u.json > $O/j1/jscan_u$u.log 2>&1
nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --c=$c --L0=$L0 --box=1.01e-6,1e-6 --b5=$O/consts/b5_path_u$u.json --start=$STARTB --json=$R/flowbox_u$u.json --chain=$R/flowboxchain_u$u.json > $R/flowbox_u$u.log 2>&1
echo "flowbox u=$u exit $?" >> $R/done.txt
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$O/consts/b5_path_u$u.json --label=$R/labelchain_u$u.json --ustar=$u --h8log=$H8 --flow=$R/flowchain_u$u.json --json=$J/jump_Kf_u$u.json > $J/jump_Kf_u$u.log 2>&1
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$O/consts/b5_path_u$u.json --label=$R/labelchain_u$u.json --ustar=$u --h8log=$H8 --flow=$R/flowboxchain_u$u.json --json=$J/jump_box_u$u.json > $J/jump_box_u$u.log 2>&1
nice -n 10 ~/venv/bin/python b1_ustar_table.py b7 --lnmin=55 --rp=$rp --adj=$O/adj/b7_adjoint_u$u.json --label=$R/labelchain_u$u.json --jump=$J/jump_Kf_u$u.json --ce_deriv=$J/jump_box_u$u.json --step=5 --json=$J/ift60_u$u.json > $J/ift60_u$u.log 2>&1
echo "b7 u=$u exit $? $(tail -1 $J/ift60_u$u.log | cut -c1-200)" >> $J/done60.txt
