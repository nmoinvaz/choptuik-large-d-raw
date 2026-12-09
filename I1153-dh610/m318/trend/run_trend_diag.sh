#!/usr/bin/env bash
# #1153 trend: jac_diag at the converged M 320 states, D 3.026, 3.024, 3.022, 3.020, one after the other (gmres 0, 6 threads, nice 10).
# Run as: systemd-run --user --unit=i1153trend -p RuntimeMaxSec=10800 bash <this file>
set -u
R=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610
O=$R/m318/trend/diag
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
for s in "3026 march/mq_D3.0260_M320.npz" "3024 march/mqr_D3.0240_M320.npz" "3022 march/mq_D3.0220_M320.npz" "3020 march/mqfr_D3.0200_M320.npz"; do
  set -- $s
  nice -n 10 python3 i1153/jac_diag.py $R/$2 $O --A 1.45e-3 --threads 6 --gmres 0 --tag trend$1 > $O/i1153trend$1.out 2>&1; echo $? > $O/i1153trend$1.rc
done
