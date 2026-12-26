# rw3g.sh: solution 3 from D 3.26 down on 128 points and more, the center series twice as long as the number of points
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low9.py walk rtwalk/s3 3 3.26 3.22 3.2 3.17 3.14 3.12 3.1 3.08 3.067 3.05 3.04 3.03 3.02 3.015 3.01 --M=128 --exe=./rtl6L --threads=4 > rw3g.log 2>&1
echo "END rc $?" >> rw3g.log
