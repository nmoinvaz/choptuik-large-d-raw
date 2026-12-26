# walk4b.sh: solution 4 walked from D 9.5 to 8.5 on 48 points, stages to 1e-19, a solve ends with a weak step below 1e-6
cd ~/Source/out-rt3start/w4
~/Source/venv-1326k/bin/python rt_low.py walk s4 4 9.25 9 8.75 8.5 --noise=1e-12,1e-19 --tol=1e-6 --kc=160 --ks=320 --exe=$HOME/Source/out-rt3start/target/quick/rtshoot --threads=4 > walk4b.log 2>&1
echo "END rc $?" >> walk4b.log
