#!/bin/zsh
cd ~/w89conerev/solver/inner_conv
for f in tail e1 lipschitz width r12 coef; do
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python -u review_cone_faults.py --mutate=$f > ~/out89conerev/fault_$f.log 2>&1; echo "exit $?" >> ~/out89conerev/fault_$f.log )
done
echo done > ~/out89conerev/faults_done
