# rw3b.sh: solution 3 on 64 points: D 6.7 again from the prediction, then down; the first states are the 48-point ones on 64 points
cd ~/Source/out-rt3low; N=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9; W=rtwalk/s3; mkdir -p $W/M64
for D in 7.6 7.9 8.2 8.5; do ./rtq3 regrid $W/M48/$D.rts $W/M64/$D.rts --M=64 --nodes=$N > /dev/null; done
cp t73/64.rts $W/M64/7.3.rts; ./rtq3 regrid $W/M48/7.rts $W/M64/7.rts --M=64 --nodes=$N > /dev/null
~/Source/venv-1326t/bin/python rt_low4.py walk $W 3 6.7 6.4 6.2 6 5.8 5.6 5.4 5.2 5 4.85 4.7 4.55 4.4 4.25 4.1 4 3.9 3.8 3.7 3.6 3.5 3.42 3.35 3.28 3.2 --M=64 --exe=./rtq3 --threads=4 > rw3b.log 2>&1
echo "END rc $?" >> rw3b.log
