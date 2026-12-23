#!/bin/zsh
# one control of b5_flow.py --cont (chain C, coarse pieces); writes ~/out366v/ctl_flow_<name>.log and .exit
name=$1
extra=""
[[ $name == tube1e12 || $name == ball1 ]] && extra="--base=$HOME/out366v/rec/flow_coarse.json"
~/out366v/flowcmd.sh ctl_$name --node=0.5 --nodearc=0.01 --mutate=$name $=extra > ~/out366v/ctl_flow_$name.log 2>&1
echo $? > ~/out366v/ctl_flow_$name.exit
