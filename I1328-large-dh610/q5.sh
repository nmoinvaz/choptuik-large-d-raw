#!/bin/bash
cd ~/Source/out-1328d; H=~/Source/out-rtC/hs2
wait-arriba log -p '^rc' log/cut_p20.log
./two.sh e d40 $H/d40n_M32.rts
./two.sh e d100 st/d100_M32.rts
./two.sh e d30p $H/d30n_M32.rts --perturb=1e-6
./two.sh e d30M24 $H/d30n_M24.rts
