#!/bin/sh
cd ~/w1128j/solver/factored_s
nice -n 10 ~/venv/bin/python join2_mp.py --solve --M=3 --D=1000 --state=/home/sprite/states/release_ls_h31_D1000.0000.npz --ks=60 --K=80 --pert= --out=/home/sprite/out1128j/raw/I1128-join-sprite/M3_D1000_ks60 > /home/sprite/out1128j/raw/I1128-join-sprite/M3_ks60.stdout 2>&1
echo "solve ks60 exit $?" >> /home/sprite/out1128j/raw/I1128-join-sprite/exitcodes.txt
for m in centre horizon state jac; do
  nice -n 10 ~/venv/bin/python join2_mp.py --check --mutate=$m > /home/sprite/out1128j/raw/I1128-join-sprite/check_mutate_$m.rerun.log 2>&1
  echo "check --mutate=$m exit $?" >> /home/sprite/out1128j/raw/I1128-join-sprite/exitcodes.txt
done
nice -n 10 ~/venv/bin/python join2_mp.py --check > /home/sprite/out1128j/raw/I1128-join-sprite/check_pass.log 2>&1
echo "check (no mutation) exit $?" >> /home/sprite/out1128j/raw/I1128-join-sprite/exitcodes.txt
