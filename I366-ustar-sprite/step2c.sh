#!/bin/zsh
# usage: step2c.sh tag u L0 rp DR Z H8x : J1 at this u*: B5(1) at Z (default 0.0089) at n0exp = L0, j1 (H2 and closing, G5 as written and split), jscan
tag=$1; u=$2; L0=$3; rp=$4; DR=$5; Z=${6:-0.0089}
cd ~/w366x/solver/proof
O=$HOME/out366x/s2_$tag
D() { echo "$1 exit $2 $3" >> $O/done.txt }
while [ ! -f $O/inner_M1.json ] || [ ! -f $O/labelflow.json ]; do sleep 5; done
nice -n 10 ~/venv/bin/python b5_bounds.py --kappa=0.3 --Z=$Z --rp=0.14 --n0exp=$L0 --box=2e-6,1e-6 --delta=$DR --json=$O/b5x.json > $O/b5x.log 2>&1; D b5x $? "$(grep -m1 'Lambda' $O/b5x.log | cut -c1-60)"
nice -n 10 ~/venv/bin/python b1_ustar_table.py j1 --ustar=$u --rp=$rp --label=$O/labelflow.json --b5=$O/b5_real.json --b5x=$O/b5x.json --z1file=$O/inner_M1.json --lnn=$L0 --lnns=$L0,70,80,100 --pad=${PAD:-1e-12} --h2json=$O/j1_h2.json > $O/j1_aswritten.log 2>&1; D j1_as_written $?
nice -n 10 ~/venv/bin/python b1_ustar_table.py j1 --split --ustar=$u --rp=$rp --label=$O/labelflow.json --b5=$O/b5_real.json --b5x=$O/b5x.json --z1file=$O/inner_M1.json --lnn=$L0 --lnns=$L0,70,80,100 --pad=${PAD:-1e-12} --h2json=$O/j1_h2.json > $O/j1_split.log 2>&1; D j1_split $?
nice -n 10 ~/venv/bin/python b1_ustar_table.py jscan --ustar=$u --label=$O/labelflow.json --b5=$O/b5_real.json --h2=$O/j1_h2.json --json=$O/jscan.json > $O/jscan.log 2>&1; D jscan $?
