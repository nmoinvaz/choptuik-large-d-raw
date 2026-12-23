#!/bin/zsh
# usage: step2.sh tag u xi r1 L0 H8json [rp] [delta_ref]  : the chain of Step 2 at one u*, with the controls
tag=$1; u=$2; xi=$3; r1=$4; L0=$5; H8=$6; rp=${7:-0.142}; DR=${8:-1,200,10,20}
cd ~/w366x/solver/proof
O=$HOME/out366x/s2_$tag; mkdir -p $O
D() { echo "$1 exit $2 $3" >> $O/done.txt }
START=$O/b5_start_Kf.json; STARTB=$O/b5_start_box.json
nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=$rp --n0exp=$L0 --box=1.2e-9,1.2e-9 --rhoW=1e6 --delta=$DR --json=$START > $O/start_Kf.log 2>&1; D start_Kf $?
nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=$rp --n0exp=$L0 --box=1.01e-6,1e-6 --rhoW=1e6 --delta=$DR --json=$STARTB > $O/start_box.log 2>&1; D start_box $?
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --width=0.002 --rp=$rp --ustar=$u --r1=$r1 --L0=$L0 --delta=$DR --json=$O/b5_path.json > $O/consts_path.log 2>&1; D consts_path $?
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --real --rp=$rp --ustar=$u --L0=$L0 --delta=$DR --json=$O/b5_real.json > $O/consts_real.log 2>&1; D consts_real $?
nice -n 10 ~/venv/bin/python b5_path_review.py domain --rp=$rp --ustar=$u --r1=$r1 > $O/domain.log 2>&1; D domain $?
nice -n 10 ~/venv/bin/python b5_path_review.py domain --rp=$rp --ustar=$u --r1=$r1 --below=0.05 > $O/domain_below.log 2>&1; D domain_below $? "(1 = caught)"
nice -n 10 ~/venv/bin/python b5_path_review.py flow --rp=$rp --ustar=$u --r1=0.0095 > $O/refuse_r1.log 2>&1; D refuse_r1_flow $? "(1 = caught)"
nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --rp=$rp --ustar=$u --r1=0.0095 --L0=$L0 --delta=$DR --json=$O/b5_path_bad.json > $O/consts_bad.log 2>&1; D consts_r1_bad $? "(1 = caught)"
# the review's start record (B5(1)'s start vector at z0, its own order) for b5_flow_review.py flow
~/venv/bin/python - $START $H8 $O/rv_record.json <<'P'
import json, sys
st = json.load(open(sys.argv[1]))[0]; h8 = json.load(open(sys.argv[2])); ss = st["supersolution"]
dl = {"P": h8["delta"]["P"], "F": h8["delta"]["Phi"], "C": h8["delta"]["C"], "v": h8["delta"]["th"]}
x0 = {k: ss["forcing"]["x"][k] + sum(dl[g] * ss["unit_" + g]["x"][k] for g in "PFCv") for k in ss["forcing"]["x"]}
order = ["P-1", "P+1", "F-1", "F+1", "C-2", "C+0", "C+2", "v+0", "v+2", "v-2"]
json.dump(dict(xs_data=[x0[k] for k in order], xPhi_sum=1.0, x_end=[1e30] * 7, trace=[]), open(sys.argv[3], "w"))
P
# lanes in parallel: (1) labelflow, adjoint, inner, j1  (2) review label  (3) review flow, reviewT   [this script runs them in sequence; start the lanes by hand to parallelize]
nice -n 10 ~/venv/bin/python b5_flow_review.py label --ustar=$u --json=$O/rv_label.json > $O/rv_label.log 2>&1; D rv_label $?
nice -n 10 ~/venv/bin/python b5_flow_review.py flow --ustar=$u --r1=$r1 --record=$O/rv_record.json --cache=$O/rv_grid.npz --json=$O/rv_flow.json > $O/rv_flow.log 2>&1; D rv_flow $?
nice -n 10 ~/venv/bin/python b5_path_review.py reviewT --ustar=$u --r1=$r1 --cache=$O/rv_grid.npz --json=$O/rv_T.json > $O/rv_T.log 2>&1; D rv_T $?
