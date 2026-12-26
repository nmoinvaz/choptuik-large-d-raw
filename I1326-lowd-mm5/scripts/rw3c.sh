# rw3c.sh: solution 3 on 64 points from D 4.55 down in short steps, on f64 factors
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low6.py walk rtwalk/s3 3 4.5 4.45 4.4 4.34 4.28 4.22 4.16 4.1 4.05 4 3.95 3.9 3.85 3.8 3.75 3.7 3.65 3.6 3.55 3.5 --M=64 --top=3e-6 --by=1/D --exe=./rtl2 --threads=4 > rw3c.log 2>&1
echo "END rc $?" >> rw3c.log
