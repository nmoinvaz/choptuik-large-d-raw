#!/bin/bash
cd ~/w364x/solver/proof
R=~/raw364x/I364-j1close3-sprite
A="--seg=$R/seg/seg_0.0072.json,$R/seg/seg_0.00855.json --flows=$R/flow/flow_0.0072.json,$R/flow/flow_0.00855.json --eps=$R/flow/eps.json --inputs=$R/inputs/inputs_M3.json --h2=$R/h2/bridge_mine.json --peak=$R/h2/peak_1.json,$R/h2/peak_2.json --ustar=0.0072,0.00855"
J82=--jarc=$R/jarc/b8m3_lcj_arc_M3_L82.json
J20=--jarc=b8m3_lcj_arc_M3_L20.json
for m in pad eps groen slow slow6; do ~/venv/bin/python j1_close_M3.py close $A $J82 --mutate=$m > $R/close/mut_$m.log 2>&1; echo "mutate=$m exit $?: $(grep -c FAIL $R/close/mut_$m.log) $(tail -2 $R/close/mut_$m.log | head -1 | cut -c1-150)"; done
~/venv/bin/python j1_close_M3.py close $A $J20 --mutate=slow > $R/close/mut_slow_L20.log 2>&1; echo "L20 slow exit $?"
~/venv/bin/python j1_close_M3.py close $A $J20 > $R/close/jarcL20.log 2>&1; echo "L20 unmutated exit $?"; tail -9 $R/close/jarcL20.log | cut -c1-210
