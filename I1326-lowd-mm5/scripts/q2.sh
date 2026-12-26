# q2.sh: solution 3 at D 8.2 at a = 0.083, the start re-expanded from 300 powers
cd ~/Source/out-lowd; L=q2.log; date -u +%T > $L; PY=~/Source/venv-1326k/bin/python
$HOME/.local/bin/wait-arriba log --pattern "^END" --existing --interval 5s --timeout 40m $HOME/Source/out-lowd/q1.log > /dev/null 2>&1
$PY reva.py s3/states/s3_D8.2_M41_J1550.txt q_82b.in 41 1550 0.083 300
nice -n 5 ./bin_dd q_82b.in q_82b.txt 6.2 0 4 6 1e-7 > q_82b.log 2>&1; echo "D 8.2 a 0.083 J 1550 rc $? $(date -u +%T) $($PY -c "import math; print('%.12f' % (2*math.pi/float(open('q_82b.txt').read().split()[3])))" 2>&1 | tail -1) $(tail -1 q_82b.log)" >> $L; cut -c1-150 q_82b.log >> $L
echo END >> $L
