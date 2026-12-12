#!/bin/bash
# #1272 control diagnosis at radius 0.15: (1) start at the stored M = 5 zero, must stay; (2) restart from the control's stop
S=<g3>
PY=$HOME/venv-i1021nb/bin/python
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
timeout 3600 nice -n 10 $PY -u hier_nb.py 5 2.718579189229888 0.9992284031945021 --x=0.1492035749173264,0.01471905249087869,0.008405346906375517,0.0014703451817031647 --xi1=0.15 --schur --procs 2 --verbose=2 > $S/m5t_stored.log 2>&1 &
P1=$!
timeout 3600 nice -n 10 $PY -u hier_nb.py 5 2.724198359 1.008386252 --x=0.147673225,0.014461108,0.008214914,0.001426879 --xi1=0.15 --schur --procs 2 --verbose=2 > $S/m5t_restart.log 2>&1 &
P2=$!
wait $P1; echo "m5t stored rc $? $(date -u +%H:%M)" >> $S/progress.txt
wait $P2; echo "m5t restart rc $? $(date -u +%H:%M)" >> $S/progress.txt
