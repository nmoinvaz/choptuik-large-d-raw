#!/bin/zsh
# usage: ctl2.sh tag u r1 L0 H8 rp mut : one control of step 2 (a mutated run of label or flow; exit 1 = caught)
tag=$1; u=$2; r1=$3; L0=$4; H8=$5; rp=$6; what=$7; mut=$8
cd ~/w366x/solver/proof
O=$HOME/out366x/s2_$tag; mkdir -p $O/ctl
if [ $what = label ]; then
  nice -n 10 ~/venv/bin/python b5_path_review.py label --rp=$rp --ustar=$u --h=4 --numax=13 --labrec=$O/labelflow.json --rvlabel=$O/rv_label.json --mutate=$mut > $O/ctl/label_$mut.log 2>&1
else
  nice -n 10 ~/venv/bin/python b5_path_review.py flow --rp=$rp --ustar=$u --r1=$r1 --L0=$L0 --b5=$O/b5_path.json --start=$O/b5_start_Kf.json --h8=$H8 --rvflow=$O/rv_flow.json --rvT=$O/rv_T.json --mutate=$mut > $O/ctl/flow_$mut.log 2>&1
fi
echo "$what --mutate=$mut exit $? $(grep -m1 'eps_flow =\|x_Phi sum\|not finite\|differs\|refused' $O/ctl/${what}_$mut.log | cut -c1-160)" >> $O/ctl/done.txt
