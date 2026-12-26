#!/bin/bash
cd ~/wthirdrev/solver/inner_conv
wait-arriba log ~/outthirdrev/fres_coef.log -p '^exit [0-9]' --timeout 30m > /dev/null 2>&1
for m in none coefblock; do
  ( ulimit -v 3000000; nice -n 10 ~/venv/bin/python -I third_review.py fresidual ~/in361third/third_56.json ~/outthirdrev/fres_$m.npz $( [ $m != none ] && echo --mutate=$m ) --record=$HOME/in361third/nk_third.json > ~/outthirdrev/fres_$m.log 2>&1; echo "exit $?" >> ~/outthirdrev/fres_$m.log )
done
