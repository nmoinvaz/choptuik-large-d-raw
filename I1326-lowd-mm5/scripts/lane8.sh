# lane8.sh: solution 3 on 64 points at the other D above 7, then 48 points of the walk's points from D 5.8 to 5.2
cd ~/Source/out-rt3low; PY=~/Source/venv-1326t/bin/python; W=rtwalk/s3; X="--exe=./rtl2 --threads=4"
$PY rt_low6.py fine $W 3 8.5 8.8 8.2 7.6 7 $X >> fine.log 2>&1; echo "END rc $?" >> fine.log
