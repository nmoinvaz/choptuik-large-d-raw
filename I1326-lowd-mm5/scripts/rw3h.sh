# rw3h.sh: solution 3 from D 3.1 down on 128 points; a constraint up to 1e-4 is allowed here and tested afterwards by solves on 192 points (fine)
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low10.py walk rtwalk/s3 3 3.1 3.08 3.067 3.05 3.04 3.03 3.02 3.015 3.01 --M=128 --constraint=1e-4 --top=1e-5 --exe=./rtl6L --threads=4 > rw3h.log 2>&1
echo "END rc $?" >> rw3h.log
