# rw3k.sh: solution 3 below D 3.01 on 192 points
cd ~/Source/out-rt3low; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915; export VECLIB_MAXIMUM_THREADS=1
~/Source/venv-1326t/bin/python rt_low14.py walk rtwalk/s3 3 3.008 3.0065 3.005 --M=192 --nodes=$N --kc=256 --exe=./rtl6L --threads=4 > rw3k.log 2>&1
echo "END rc $?" >> rw3k.log
