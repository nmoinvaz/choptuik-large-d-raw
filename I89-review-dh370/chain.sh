#!/bin/bash
# chain.sh D: centre then interval for one D
O=/home/nathan/Source/out-89rev; D=$1; n=$((D-2))
$O/drive.sh centre_$D nk_box_second.py centre --amin=1/$n --bmax=1/$n --cdeg=0 --JC=80 --rho=41/1024 --out=$O/centre/e_$D.json.gz
$O/drive.sh box_$D nk_box_second.py interval 0 --cut=1 --pd=0 --J=72 --Jw=160 --L=151 --ratio=11/10 --centre=$O/centre/e_$D.json.gz --out=$O/box/$D
