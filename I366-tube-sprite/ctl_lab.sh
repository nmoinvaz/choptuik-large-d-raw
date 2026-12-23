#!/bin/zsh
name=$1
cd ~/w366v/solver/proof
extra=""
[[ $name == tube1e12 ]] && extra="--base=$HOME/out366v/rec/b5_labelflow_path_u0.00919681.json"
[[ $name == tube1e6 ]] && extra="--base=$HOME/out366v/rec/b5_labelflow_path_u0.00919681.json --tubefac=1e6"
[[ $name == cover ]] && extra="--tube=disc"
mut=$name; [[ $name == tube1e6 ]] && mut=tube1e12
nice -n 10 ~/venv/bin/python b5_labelflow.py --ustar=0.00919681 --z1=0.0005 --dU=6 --box=1.2e-9 --rp=0.141 --mutate=$mut $=extra > ~/out366v/ctl_lab_$name.log 2>&1
echo $? > ~/out366v/ctl_lab_$name.exit
