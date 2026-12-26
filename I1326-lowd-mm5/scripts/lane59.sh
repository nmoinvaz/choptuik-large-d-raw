# lane59.sh: solution 3 at D 3.0032 and 3.004 on 256 points from their states on 192
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1
~/Source/venv-1326t/bin/python rt_low15.py fine rtwalk/s3 3 3.0032 3.004 --kc=320 --exe=./rtl10 --threads=4 > fine256b.log 2>&1; echo "END rc $?" >> fine256b.log
