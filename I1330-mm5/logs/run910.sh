#!/bin/sh
# solutions 9 and 10, one after the other, once solution 8's run is over
cd /Users/nathan/Source/out-1330modes || exit 2
wait-arriba log run8.log -p "done s8" --existing --timeout 1h > /dev/null || exit 3
sh run_big.sh 9 s9n0__s9_Dinf_M57_J170_a0.028.txt s9a__s9_Dinf_M41_J130_a0.028.txt 110 37 120 41 1.08 > run9.log 2>&1
sh run_big.sh 10 nodes10__s10_Dinf_M57_J250_a0.0171022.txt nodes10__s10_Dinf_M49_J210_a0.0177863.txt 120 43 130 45 1.05 > run10.log 2>&1
