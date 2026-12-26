# walk4.sh: solution 4 walked from D 9.5 to 8.5 on 48 points, stages to 1e-19
cd ~/Source/out-rt3start/w4; mkdir -p s4/M48; cp ../sigma/s4_9.5.rts s4/M48/9.5.rts; cp ../sigma/s4_10.rts s4/M48/10.rts; cp seeds/*.rts s4/M48/
~/Source/venv-1326k/bin/python rt_low.py walk s4 4 9.25 9 8.75 8.5 --noise=1e-12,1e-19 --kc=160 --ks=320 --exe=$HOME/Source/out-rt3start/target/quick/rtshoot --threads=4 > walk4.log 2>&1
echo "END rc $?" >> walk4.log
