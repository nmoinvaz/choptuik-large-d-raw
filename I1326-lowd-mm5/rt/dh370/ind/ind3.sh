# ind3.sh: solution 4 at D 9 from its series state on 57 harmonics
cd $HOME/Source/out-rt3start
$HOME/Source/venv-1326k/bin/python repo/solver/rt/series_to_rt.py ind/s4_D9_M57_J2000.txt 9 ind/s4_9.rts > ind/s4_9.log 2>&1; echo "s4_9 rc $?" >> ind/all3.log
