#!/bin/zsh
# the final rerun with the committed code: the CSVs must come out the same
cd ~/w89cone/solver/inner_conv
B=~/work89; L=~/out89cone; R=/home/sprite/in361box4
PY=(nice -n 10 $HOME/venv/bin/python cone_range.py)
b1="--box=1,0,1/2000,$B/x1/poly.json,$B/x1/box1p/join33.log"
b2="--box=2,1/2000,13/10000,$B/x2/poly.json,$B/x2/box2p/join41.log"
b3="--box=3,13/10000,21/6250,$B/x3/poly.json,$B/x3/box3p/join61.log"
b4="--box=4,21/6250,1/198,$R/join/box4/poly.json,$R/box4-join.log"
n1="$b1,$B/x1/box1p,33"; n2="$b2,$B/x2/box2p,41"; n3="$b3,$B/x3/box3p,61"; n4="$b4,$R/join/box4,55"
cp data/cone_range.csv /tmp/cone_range_before.csv; cp data/cone_range_nodes.csv /tmp/cone_range_nodes_before.csv
echo "start $(date -u '+%F %H:%M')" > $L/codes_final2.txt
"${PY[@]}" run --sub=32 --procs=3 --csv=data/cone_range.csv $b1 $b2 $b3 $b4 > $L/run_final2.log 2>&1; echo "run $?" >> $L/codes_final2.txt
"${PY[@]}" nodes --procs=3 --csv=data/cone_range_nodes.csv $n1 $n2 $n3 $n4 > $L/nodes_final2.log 2>&1; echo "nodes $?" >> $L/codes_final2.txt
"${PY[@]}" fit --csv=data/cone_range_nodes.csv > $L/fit_final2.log 2>&1; echo "fit $?" >> $L/codes_final2.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1e6 > $L/planted_r6_final2.log 2>&1; echo "planted_r6 $?" >> $L/codes_final2.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1e6 --mutate=nochange > $L/ctl_nochange_final2.log 2>&1; echo "planted_r6 --mutate=nochange $?" >> $L/codes_final2.txt
echo "done $(date -u '+%F %H:%M')" >> $L/codes_final2.txt
