#!/bin/bash
# #1153: jac_diag at the converged M 320 state of D 3.019 (gmres 0, 6 threads, nice 10). Run as: systemd-run --user --unit=i1153diag319 -p RuntimeMaxSec=10800 bash <this file>
set -u
R=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610
O=$R/m319/diag
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/jac_diag.py $R/m319/m319r_D3.0190_M320.npz $O --A 1.45e-3 --threads 6 --gmres 0 --tag diag319 > $O/i1153diag319.out 2>&1
echo $? > $O/i1153diag319.rc
