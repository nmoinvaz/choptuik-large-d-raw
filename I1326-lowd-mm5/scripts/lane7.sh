# lane7.sh: solution 3 with the new stages: 64 points at D 9.1 and 7.9 from the 48-point states, then upward from D 6.7 to 8.5 on 48 points, then the rest on 64
cd ~/Source/out-rt3low; PY=~/Source/venv-1326t/bin/python; W=rtwalk/s3; U=rtup/s3; X="--exe=./rtl2 --threads=4"
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h deep/all.log > /dev/null
$PY rt_low6.py fine $W 3 9.1 7.9 $X > fine.log 2>&1
$PY rt_low6.py walk $U 3 7 7.3 7.6 7.9 8.2 8.5 --by=1/D --top=1 $X > up.log 2>&1; echo "END rc $?" >> up.log
$PY rt_low6.py fine $W 3 8.8 8.5 8.2 7.6 7 $X >> fine.log 2>&1; echo "END rc $?" >> fine.log
