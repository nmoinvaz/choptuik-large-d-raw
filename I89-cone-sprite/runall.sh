#!/bin/zsh
# every run of the task, one after the other, logs in ~/out89cone, exit codes in codes.txt
cd ~/w89cone/solver/inner_conv
B=~/work89; L=~/out89cone; R=/home/sprite/in361box4
PY=(nice -n 10 $HOME/venv/bin/python cone_range.py)
b1="--box=1,0,1/2000,$B/x1/poly.json,$B/x1/box1p/join33.log"
b2="--box=2,1/2000,13/10000,$B/x2/poly.json,$B/x2/box2p/join41.log"
b3="--box=3,13/10000,21/6250,$B/x3/poly.json,$B/x3/box3p/join61.log"
b4="--box=4,21/6250,1/198,$R/join/box4/poly.json,$R/box4-join.log"
n1="$b1,$B/x1/box1p,33"; n2="$b2,$B/x2/box2p,41"; n3="$b3,$B/x3/box3p,61"; n4="$b4,$R/join/box4,55"
echo "start $(date -u '+%F %H:%M')" > $L/codes.txt
"${PY[@]}" run --sub=32 --procs=4 --csv=data/cone_range.csv $b1 $b2 $b3 $b4 > $L/run.log 2>&1; echo "run $?" >> $L/codes.txt
"${PY[@]}" nodes --procs=4 --csv=data/cone_range_nodes.csv $n1 $n2 $n3 $n4 > $L/nodes.log 2>&1; echo "nodes $?" >> $L/codes.txt
( "${PY[@]}" single --procs=2 $b1 --at=1/99998:1.536706 --at=1/9998:1.536317; "${PY[@]}" single --procs=2 $b2 --at=1/998:1.532498; "${PY[@]}" single --procs=2 $b3 --at=1/298:1.523104 ) > $L/single.log 2>&1; echo "single $?" >> $L/codes.txt
"${PY[@]}" fit --csv=data/cone_range_nodes.csv > $L/fit.log 2>&1; echo "fit $?" >> $L/codes.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1 > $L/planted.log 2>&1; echo "planted $?" >> $L/codes.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1e6 > $L/planted_r6.log 2>&1; echo "planted_r6 $?" >> $L/codes.txt
echo "done $(date -u '+%F %H:%M')" >> $L/codes.txt
