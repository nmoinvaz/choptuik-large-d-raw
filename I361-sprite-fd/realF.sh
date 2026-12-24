#!/bin/zsh
while pgrep -f final3.sh > /dev/null; do sleep 15; done
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
ulimit -v 6800000
nice -n 10 ~/venv/bin/python -u nk_point_probe.py $HOME/out361fd/center_D2000c.json 2000 50 27 --module=$HOME/rev/nk_point_dev.py --Jc=90 --Mc=51 --M2=105 --d1=16 --rho=41/1024 --cols=120 --procs=3 --skip=E,sup --out=$HOME/out361fd/probe_realF.json > ~/out361fd/realF.log 2>&1
echo "realF exit $?" >> ~/out361fd/realF_summary.txt
