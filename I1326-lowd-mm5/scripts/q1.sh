# q1.sh: solution 3 at D 8.2 at a second a; then one step of the fixed-point build from the double-double state at D 7.9
cd ~/Source/out-lowd; L=q1.log; date -u +%T > $L; PY=~/Source/venv-1326k/bin/python
$HOME/.local/bin/wait-arriba log --pattern "^END" --existing --interval 5s --timeout 10m $HOME/Source/out-lowd/mut.log > /dev/null 2>&1
P() { $PY -c "import math; print('%.12f' % (2*math.pi/float(open('$1').read().split()[3])))"; }
$PY reva.py s3/states/s3_D8.2_M41_J1550.txt q_82.in 41 1550 0.086 100
nice -n 8 ./bin_dd q_82.in q_82.txt 6.2 0 4 10 1e-7 > q_82.log 2>&1; echo "D 8.2 a 0.086 J 1550 rc $? $(date -u +%T) $(P q_82.txt) $(tail -1 q_82.log)" >> $L
nice -n 8 ./bin_base s3/states/s3_D7.9_M41_J1550.txt q_79.txt 5.9 0 4 1 1e-6 > q_79.log 2>&1; echo "D 7.9 fixed-point step from the double-double state rc $? $(date -u +%T)" >> $L; cat q_79.log >> $L; [ -e q_79.txt ] && P q_79.txt >> $L
echo END >> $L
