# rw3m.sh: solution 3 below D 3.0065 on 192 points, the starts by nine states in ln(D - 3)
cd ~/Source/out-rt3low; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915; export VECLIB_MAXIMUM_THREADS=1
~/Source/venv-1326t/bin/python rt_low15.py walk rtwalk/s3 3 3.005 3.004 3.0032 3.0026 3.0021 3.0017 --M=192 --nodes=$N --kc=256 --exe=./rtl6L --threads=4 > rw3m.log 2>&1
echo "END rc $?" >> rw3m.log
