# rw3f.sh: solution 3 past the expected maximum of Delta (D 3.067) to D 3.01, 128 points and more, in sqrt(D - 3)
cd ~/Source/out-rt3low
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 3h rw3e.log > /dev/null
~/Source/venv-1326t/bin/python rt_low8.py walk rtwalk/s3 3 3.08 3.067 3.05 3.04 3.03 3.02 3.015 3.01 --M=$(ls rtwalk/s3 | sed -n 's/^M//p' | sort -n | tail -1) --exe=./rtl4L --threads=4 > rw3f.log 2>&1
echo "END rc $?" >> rw3f.log
