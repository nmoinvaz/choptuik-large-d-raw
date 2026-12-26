# lane2.sh: solution 3's checks, one after another on 4 threads: 48 points at D 6.2 and 6, the walk upward, 64 points above D 7, 48 points below D 6
cd ~/Source/out-rt3low; PY=~/Source/venv-1326t/bin/python; N=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9; W=rtwalk/s3; U=rtup/s3
$PY rt_low5.py coarse $W 3 6.2 6 --exe=./rtq5 --threads=4 > coarse.log 2>&1
~/.local/bin/wait-arriba file --timeout 3h $W/M64/5.8.rts > /dev/null
mkdir -p $U/M48; for D in 6.7 6.4 6.2 6 5.8; do ./rtq5 regrid $W/M64/$D.rts $U/M48/$D.rts --M=48 --nodes=$N > /dev/null; done
$PY rt_low5.py walk $U 3 7 7.3 7.6 7.9 8.2 8.5 --by=1/D --top=1 --exe=./rtq5 --threads=4 > up.log 2>&1; echo "END rc $?" >> up.log
$PY rt_low5.py fine $W 3 9.1 8.8 8.5 8.2 7.9 7.6 7.3 7 --exe=./rtq5 --threads=4 > fine.log 2>&1; echo "END rc $?" >> fine.log
$PY rt_low5.py coarse $W 3 5.8 5.6 5.4 5.2 --exe=./rtq5 --threads=4 >> coarse.log 2>&1; echo "END rc $?" >> coarse.log
