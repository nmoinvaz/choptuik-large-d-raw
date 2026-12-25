#!/bin/zsh
source ~/out89conerev/boxes.sh
cd ~/w89conerev/solver/inner_conv
( ulimit -v 4500000
nice -n 10 ~/venv/bin/python -I review_cone_range.py box $b4 --sub=40 --only=all --N=80 --L=48 --procs=3 --csv=data/review_cone_range_box4.csv
echo "exit $?" )
