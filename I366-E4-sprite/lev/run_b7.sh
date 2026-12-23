#!/usr/bin/env bash
# usage: run_b7.sh TAG FLOWKF FLOWBOX B5   -> jump_TAG_Kf.json, jump_TAG_box.json, ift_TAG.json  (from the repo's solver/proof)
O=$HOME/out366p/lev; C=$HOME/out366p/chain_e4; H=$HOME/out366p/h8_E4.json
T=$1; FK=$2; FB=$3; B5=${4:-$C/b5_path.json}
cd $HOME/w366p/solver/proof
PY=$HOME/venv/bin/python
nice -n 10 $PY b5_jump.py --cont --b5=$B5 --label=$C/labelchain.json --ustar=0.01359556 --h8log=$H --flow=$FK --json=$O/jump_${T}_Kf.json > $O/jump_${T}_Kf.log 2>&1; echo "jumpKf $?"
nice -n 10 $PY b5_jump.py --cont --b5=$B5 --label=$C/labelchain.json --ustar=0.01359556 --h8log=$H --flow=$FB --json=$O/jump_${T}_box.json > $O/jump_${T}_box.log 2>&1; echo "jumpbox $?"
nice -n 10 $PY b1_ustar_table.py b7 --lnmin=55 --rp=0.139 --adj=$C/b7_adjoint.json --label=$C/labelchain.json --jump=$O/jump_${T}_Kf.json --ce_deriv=$O/jump_${T}_box.json --step=5 --json=$O/ift_${T}.json > $O/ift_${T}.log 2>&1; echo "b7 $?"
tail -n 1 $O/ift_${T}.log | cut -c1-250
