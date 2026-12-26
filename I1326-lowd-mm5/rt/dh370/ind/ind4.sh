# ind4.sh: solution 4 at D 9 again on 256 points in time, for more harmonics
cd $HOME/Source/out-rt3start
$HOME/Source/venv-1326k/bin/python repo/solver/rt/series_to_rt.py ind/s4_D9_M57_J2000.txt 9 ind/s4_9g.rts --grid=256 > ind/s4_9g.log 2>&1; echo "s4_9g rc $?" >> ind/all3.log
