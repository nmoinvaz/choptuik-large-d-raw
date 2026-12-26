# lane60.sh: solution 3 at D 3.0017 on 256 points with rtl10, 4 threads
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1
~/Source/venv-1326t/bin/python rt_low15.py walk rtwalk/s3 3 3.0017 --M=256 --kc=320 --exe=./rtl10 --threads=4 > rw3p.log 2>&1; echo "END rc $?" >> rw3p.log
