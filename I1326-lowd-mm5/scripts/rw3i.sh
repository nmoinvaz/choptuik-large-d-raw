# rw3i.sh: solution 3 below D 3.067 on 128 points with a center series of 384 powers
cd ~/Source/out-rt3low
~/Source/venv-1326t/bin/python rt_low11.py walk rtwalk/s3 3 3.058 3.05 3.043 3.037 3.032 3.0275 3.0235 3.02 3.0175 3.015 3.013 3.0115 3.01 --M=128 --kc=384 --constraint=1e-4 --top=1e-5 --min=0.0005 --exe=./rtl6L --threads=4 > rw3i.log 2>&1
echo "END rc $?" >> rw3i.log
