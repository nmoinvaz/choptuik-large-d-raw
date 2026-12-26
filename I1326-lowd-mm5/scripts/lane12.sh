# lane12.sh: solution 3's second setting (other nodes, orders and tau_c) on one size more points, at four places of the walk
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low7.py nodes rtwalk/s3 3 4.7 5.4 4.34 6.7 --up=1 --exe=./rtl2 --threads=4 > nodes.log 2>&1; echo "END rc $?" >> nodes.log
