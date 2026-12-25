#!/bin/zsh
cd ~/w89cone/solver/inner_conv
B=~/work89; L=~/out89cone; R=/home/sprite/in361box4
PY=(nice -n 10 $HOME/venv/bin/python cone_range.py)
b1="--box=1,0,1/2000,$B/x1/poly.json,$B/x1/box1p/join33.log"
b2="--box=2,1/2000,13/10000,$B/x2/poly.json,$B/x2/box2p/join41.log"
b3="--box=3,13/10000,21/6250,$B/x3/poly.json,$B/x3/box3p/join61.log"
b4="--box=4,21/6250,1/198,$R/join/box4/poly.json,$R/box4-join.log"
n4="$b4,$R/join/box4,55"
echo "start $(date -u '+%F %H:%M')" > $L/codes_final3.txt
( "${PY[@]}" single --procs=2 $b1 --at=1/99998:1.536706 --at=1/9998:1.536317; "${PY[@]}" single --procs=2 $b2 --at=1/998:1.532498; "${PY[@]}" single --procs=2 $b3 --at=1/298:1.523104 ) > $L/single_final3.log 2>&1; echo "single $?" >> $L/codes_final3.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1 > $L/planted_r1_final3.log 2>&1; echo "planted_r1 $?" >> $L/codes_final3.txt
"${PY[@]}" run --sub=4 --procs=4 --noreach --defect=1 --mutate=cone $b3 $b4 > $L/ctl_cone.log 2>&1; echo "run --mutate=cone $?" >> $L/codes_final3.txt
"${PY[@]}" run --sub=4 --procs=4 --noreach --defect=1 --mutate=dropsub $b4 > $L/ctl_dropsub.log 2>&1; echo "run --mutate=dropsub $?" >> $L/codes_final3.txt
"${PY[@]}" run --sub=4 --procs=4 --noreach --defect=1 --mutate=wrongbox $b3 $b4 > $L/ctl_wrongbox.log 2>&1; echo "run --mutate=wrongbox $?" >> $L/codes_final3.txt
"${PY[@]}" planted $b4 --at=1/200 --rscale=1 --mutate=nochange > $L/ctl_nochange_r1.log 2>&1; echo "planted --rscale=1 --mutate=nochange $?" >> $L/codes_final3.txt
"${PY[@]}" nodes --procs=4 --mutate=cone $n4 > $L/ctl_nodes_cone.log 2>&1; echo "nodes --mutate=cone $?" >> $L/codes_final3.txt
echo "done $(date -u '+%F %H:%M')" >> $L/codes_final3.txt
