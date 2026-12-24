#!/bin/bash
O=/Users/nathan/Source/out-89
for D in 100000 10000 1000 300; do
  n=$((D-2))
  $O/drive.sh centre_$D nk_box_second.py centre --amin=1/$n --bmax=1/$n --cdeg=0 --JC=80 --rho=41/1024 --out=$O/centre/e_$D.json.gz
done
for D in 100000 10000 1000 300; do
  n=$((D-2))
  $O/drive.sh centreoff_$D nk_box_second.py centre --amin=1000001/$((n*1000000)) --bmax=1000001/$((n*1000000)) --cdeg=0 --JC=80 --rho=41/1024 --out=$O/centre/off_$D.json.gz
done
