# rw3e.sh: solution 3 from D 3.3 down on 128 points, in sqrt(D - 3)
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; W=rtwalk/s3; mkdir -p $W/M128
for D in 3.35 3.4 3.45 3.5 3.55 3.6 3.65 3.7; do [ -f $W/M128/$D.rts ] || ./rtl4L regrid $W/M96/$D.rts $W/M128/$D.rts --M=128 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9; done > rw3e.regrid.log 2>&1
~/Source/venv-1326t/bin/python rt_low8.py walk $W 3 3.3 3.26 3.22 3.2 3.17 3.14 3.12 3.1 --M=128 --exe=./rtl4L --threads=4 > rw3e.log 2>&1
echo "END rc $?" >> rw3e.log
