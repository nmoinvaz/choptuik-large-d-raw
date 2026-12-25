#!/bin/bash
# faultrun.sh NAME: interval of the D 1000 centre with the fault copy nk_box_second_f89_NAME.py
O=/home/nathan/Source/out-89rev; N=$1
cd /home/nathan/Source/choptuik-89rev/solver/inner_conv
$O/drive.sh fault_$N nk_box_second_f89_$N.py interval 0 --cut=1 --pd=0 --J=72 --Jw=160 --L=151 --ratio=11/10 --centre=$O/centre/e_1000.json.gz --out=$O/faults/$N
