# ind2.sh: the converter that finds its own range and grid: solution 4 at D 10 (regression) and 9.5, solution 3 at D 8.2 with another a
cd $HOME/Source/out-rt3start; PY=$HOME/Source/venv-1326k/bin/python; rm -f ind/all2.log
one() { $PY repo/solver/rt/series_to_rt.py ind/$1 $2 ind/$3.rts > ind/$3.log 2>&1; echo "$3 rc $?" >> ind/all2.log; }
one s4_D10_M49_J1400.txt 10 s4_10 & one s4_D9.5_M49_J1800.txt 9.5 s4_9.5 & one q_82b.txt 8.2 a83_8.2 & wait
echo END >> ind/all2.log
