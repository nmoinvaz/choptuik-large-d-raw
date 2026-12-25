#!/bin/bash
# the light cone's last terms by order and last node, and |F| there
cd ~/Source/out-1328d; export RAYON_NUM_THREADS=4
for D in 40 100; do for L in 0.9 0.8 0.7 0.6; do S=bench/n${D}_L$L.rts
[ $L = 0.9 ] && { S=st/n_100_qd.rts; [ $D = 40 ] && S=st/n_40.020065_qd.rts; }
for ks in 60 90 140 200 300; do echo "D $D last $L ks $ks $(nice -n 10 timeout 200 bin/rtshoot-z resid $S --prec=q --plan_tol=1e-42 --kt=50 --kc=90 --ks=$ks 2>&1 | grep -o 'max|F| [^;]*\|light cone [^;]*\|warning.*\|rror.*' | tr '\n' ' ')"; done; done; done
