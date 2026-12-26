# rw3l.sh: solution 3 below D 3.005 on 192 points
cd ~/Source/out-rt3low; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915; export VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 2s --timeout 4h rw3k.log > /dev/null 2>&1
~/Source/venv-1326t/bin/python rt_low14.py walk rtwalk/s3 3 3.004 3.003 3.0022 --M=192 --nodes=$N --kc=256 --exe=./rtl6L --threads=4 > rw3l.log 2>&1
echo "END rc $?" >> rw3l.log
