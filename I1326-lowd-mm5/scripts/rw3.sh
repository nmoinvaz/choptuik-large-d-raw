# rw3.sh: solution 3 from D 7.3 down on 48 points and up
cd ~/Source/out-rt3low; export PATH=$HOME/.local/bin:/opt/homebrew/bin:$PATH
~/Source/venv-1326t/bin/python rt_low.py walk rtwalk/s3 3 7 6.7 6.4 6.2 6 5.8 5.6 5.4 5.2 5 4.8 4.65 4.5 4.35 4.2 4.1 4 3.9 3.8 3.7 3.6 3.5 3.42 3.35 3.28 3.2 --exe=./rtq3 --threads=4 > rw3.log 2>&1
echo "END rc $?" >> rw3.log
