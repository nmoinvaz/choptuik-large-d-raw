#!/bin/bash
cd /home/nathan/Source/out-361nk/s2/arch346/solver/inner_conv
for m in shift inverse; do
  /usr/bin/time -v nice -n 10 /home/nathan/Source/venv-1326m/bin/python nk_point.py /home/nathan/Source/out-361nk/s2/centre_36_big.json inf 90 41 --Jc=130 --Mc=121 --rho=1/36 --M2=161 --dN=80 --dL=130 --mutate=$m > /home/nathan/Source/out-361nk/s2/ctl_$m.log 2>&1
  echo "$m exit $?" >> /home/nathan/Source/out-361nk/s2/ctl_exits.log
done
