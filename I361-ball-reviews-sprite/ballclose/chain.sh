#!/bin/bash
cd ~/wballclose/solver/inner_conv; C=$HOME/in361b/centre_36_m131.json; O=$HOME/outballclose/chain; mkdir -p $O; export OMP_NUM_THREADS=1
rm -f data/mode_cut_h2plain.csv data/mode_cut_h2scan.csv
common="--af=0.2 --q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --nth=1200 --sigmas=0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6"
# the table of section 9
nice -n 10 ~/venv/bin/python mode_cut.py logprofile $C --Js=72,80 --Ns=91,96,101 $common --h2=plain --h3=extend --h2env=147:1:0.2231 --out=$O/main.npz > $O/main_lp.log 2>&1
nice -n 10 ~/venv/bin/python mode_cut.py run $C $O/main.npz --Ns=91,96,101 --Nmax=101 --K=400 --label=h2plain_env147 --out=data/mode_cut_h2plain.csv > $O/main_run.log 2>&1
# the scan of section 10.5 (J 80, N 101)
for spec in "flat:--h2=plain --h3=extend" "env147:--h2=plain --h3=extend --h2env=147:1:0.2231" "env180:--h2=plain --h3=extend --h2env=180:1:0.2231" "env200:--h2=plain --h3=extend --h2env=200:1:0.2231" "env220:--h2=plain --h3=extend --h2env=220:1:0.2231" "legacy_F1only:--h2=legacy --h3=legacy" "noomegaz:--h2=plain --h3=extend --h2env=147:1:0.2231 --mutate=noomegaz"; do
  n=${spec%%:*}; fl=${spec#*:}
  nice -n 10 ~/venv/bin/python mode_cut.py logprofile $C --Js=80 --Ns=101 $common $fl --out=$O/$n.npz > $O/${n}_lp.log 2>&1
  nice -n 10 ~/venv/bin/python mode_cut.py run $C $O/$n.npz --Ns=101 --Nmax=101 --K=400 --label=$n --out=data/mode_cut_h2scan.csv > $O/${n}_run.log 2>&1
done
echo done > $O/done
