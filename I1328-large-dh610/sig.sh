#!/bin/bash
# sig.sh BIN: smallest singular values against D, M and the harmonics kept, in double-double
cd ~/Source/out-1328d; C=~/Source/out-rtC; export RAYON_NUM_THREADS=${T:-2}
s(){ nice -n 10 bin/rtshoot-$1 sigma "${@:2}" --prec=d --weak=6 --sweeps=6 2>&1 | grep -v "^$"; }
B=${1:-a}
for f in $C/sol/d4_M32 $C/sol/d6_M32 $C/sol/d10_M32; do s $B $f.rts; done
echo "validation done $(date -u +%T)"
for m in 32 16 24; do for d in 20 30 40; do s $B $C/hs2/d${d}n_M$m.rts; done; done
for m in 32 16 24; do s $B $C/hs2/d100n_M$m.rts || s $B $C/hs/d100n_M$m.rts; done
s $B $C/hs/d100n_M32.rts
for h in 5 8 10 12; do for f in hs2/d20n_M32 hs2/d30n_M32 hs2/d40n_M32 hs/d100n_M32; do s $B $C/$f.rts --harm=$h; done; done
echo "sig done $(date -u +%T)"
