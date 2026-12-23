#!/bin/zsh
# controls of b5_flow.py --cont at u* = 0.00898704 (coarse pieces); every one must exit 1
cd ~/w366t/solver/proof
O=$HOME/out366t
B=(--cont --L0=80 --r1=0.008497 --ustar=0.00898704 --dU=4 --node=0.5 --nodearc=0.01 --boxre=1.01e-6 --boxim=1e-6 --b5=$O/b5_bounds_k0.3_Z0.0090.json --h8log=$O/b8m_h8_zb0.0090.out)
for m in "$@"; do
  if [ "$m" = ball1 ]; then
    nice -n 10 ~/venv/bin/python b5_flow.py $B --mutate=ball1 --base=$O/final_flow_A_box.json > $O/ctl_flow_$m.log 2>&1; echo "exit $?" >> $O/ctl_flow_$m.log
  elif [ "$m" = leave ]; then
    nice -n 10 ~/venv/bin/python b5_flow.py --cont --L0=80 --r1=0.0087 --ustar=0.0092 --dU=4 --node=0.5 --nodearc=0.01 --boxre=1.01e-6 --boxim=1e-6 --b5=$O/b5_bounds_k0.3_Z0.0090.json --h8log=$O/b8m_h8_zb0.0090.out > $O/ctl_flow_$m.log 2>&1; echo "exit $?" >> $O/ctl_flow_$m.log
  elif [ "$m" = none ]; then
    nice -n 10 ~/venv/bin/python b5_flow.py $B > $O/ctl_flow_$m.log 2>&1; echo "exit $?" >> $O/ctl_flow_$m.log
  else
    nice -n 10 ~/venv/bin/python b5_flow.py $B --mutate=$m > $O/ctl_flow_$m.log 2>&1; echo "exit $?" >> $O/ctl_flow_$m.log
  fi
done
