#!/bin/zsh
source ~/out89conerev/boxes.sh
cd ~/w89conerev/solver/inner_conv
( ulimit -v 4500000
nice -n 10 ~/venv/bin/python -I review_cone_range.py box $b1 $b2 $b3 $b4 --sub=32 --only=first,last --N=80 --L=48 --procs=4 --csv=data/review_cone_range.csv
echo "exit $?" )
