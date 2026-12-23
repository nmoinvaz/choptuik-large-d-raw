#!/bin/bash
# reruns the quick checks from the committed tree; writes exit codes
cd ~/w364n/solver/proof
P="nice -n 10 $HOME/venv/bin/python"
OUT=~/out364n/final; mkdir -p $OUT; : > $OUT/exit_codes.txt
run() { name=$1; shift; "$@" > $OUT/$name.log 2>&1; echo "$name: exit $? : $*" >> $OUT/exit_codes.txt; }
run J_M1 $P b8m3_lcj.py --M=1 --log=b8m_lc_K4.log --L0=73.89 --ustar=0.0081 --json=$OUT/J_M1.json
for L in 66 100 180; do run J_M3_L$L $P b8m3_lcj.py --M=3 --log=b8m3_lc_full_zb0.003495_L$L.json --L0=$L --zb=0.003495 --ustar=0.00349 --json=$OUT/J_M3_L$L.json; run lipcheck_L$L $P b8m_lc.py --lipcheck=b8m3_lc_full_lip_zb0.003495_L$L.json; done
for m in kernel Om Om1 ustar xF radius nolip box; do run J_M3_mut_$m $P b8m3_lcj.py --M=3 --log=b8m3_lc_full_zb0.003495_L100.json --L0=100 --zb=0.003495 --ustar=0.00349 --mutate=$m; run J_M1_mut_$m $P b8m3_lcj.py --M=1 --log=b8m_lc_K4.log --L0=73.89 --ustar=0.0081 --mutate=$m; done
run J_M3_ustar_above $P b8m3_lcj.py --M=3 --log=b8m3_lc_full_zb0.003495_L100.json --L0=100 --zb=0.003495 --ustar=0.0035
run Jarc_M1_L45 $P b8m3_lcj.py --M=1 --outer=arc --log=b8m3_lc_arc_M1_L45.json --L0=45 --json=$OUT/Jarc_M1.json
run Jarc_M3_L20 $P b8m3_lcj.py --M=3 --outer=arc --log=b8m3_lc_arc_M3_L20.json --L0=20 --json=$OUT/Jarc_M3.json
run probe_M1 $P b8m3_lcj_probe.py --M=1 --json=b8m3_lcj_m1_L73.89.json --K=8
run probe_M3 $P b8m3_lcj_probe.py --M=3 --json=b8m3_lcj_zb0.003495_L100.json --K=6
for m in scale omega; do run probe_M3_mut_$m $P b8m3_lcj_probe.py --M=3 --json=b8m3_lcj_zb0.003495_L100.json --K=6 --mutate=$m; done
run sigma_M3 $P b8m3_sigma.py check
run sigma_M1 $P b8m3_sigma.py check --M=1
for m in conjF boxim; do run sigma_mut_$m $P b8m3_sigma.py check --mutate=$m; done
