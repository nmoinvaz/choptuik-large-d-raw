# rw3d.sh: solution 3 from D 3.5 down in sqrt(D - 3), derivatives only below singular values of 1e-8
cd ~/Source/out-rt3low
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 2h rw3c.log > /dev/null
~/Source/venv-1326t/bin/python rt_low7.py walk rtwalk/s3 3 3.45 3.4 3.35 3.3 3.26 3.22 3.19 3.16 3.13 3.1 --M=96 --top=2e-6 --exe=./rtl4L --threads=4 > rw3d.log 2>&1
echo "END rc $?" >> rw3d.log
