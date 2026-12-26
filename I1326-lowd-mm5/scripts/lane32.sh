# lane32.sh: solution 3's 128-point states again on 192 points, the second lane
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low11.py fine rtwalk/s3 3 3.08 3.12 3.14 3.17 --exe=./rtl6L --threads=4 > fine3.log 2>&1; echo "END rc $?" >> fine3.log
