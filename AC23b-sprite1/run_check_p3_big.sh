#!/bin/zsh
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; C=~/outac23b/checks
echo "\$ python ks_det.py check p3_D3 xm2 xm1 xm3 fine --range=7000,7040 --n=400 --big=7018.58+3j:128" > $C/d_p3D3_top.log
nice -n 10 python ks_det.py check $O/p3_D3_xm2.json $O/p3_D3_xm1.json $O/p3_D3_xm3.json $O/p3_D3_fine.json --range=7000,7040 --n=400 --big=7018.58+3j:128 --acb=128 2>&1 | grep -v Warn | grep -v "ratio = " >> $C/d_p3D3_top.log
echo "exit code ${pipestatus[1]}" >> $C/d_p3D3_top.log
