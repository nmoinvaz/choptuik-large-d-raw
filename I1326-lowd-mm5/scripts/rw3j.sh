# rw3j.sh: solution 3 below D 3.067 on 192 points, from states solved on 192 points and the 128-point ones above them on the same nodes
cd ~/Source/out-rt3low; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h fine_3.1.log > /dev/null
mv rtwalk/s3/M192 rtwalk/M192_oldnodes; mkdir rtwalk/s3/M192
for D in 3.1 3.08 3.067 3.12; do [ -f rtwalk/s3/fine192/$D.rts ] && cp rtwalk/s3/fine192/$D.rts rtwalk/s3/M192/; done
for D in 3.12 3.14 3.17 3.2 3.22; do [ -f rtwalk/s3/M192/$D.rts ] || ./rtl6L regrid rtwalk/s3/M128/$D.rts rtwalk/s3/M192/$D.rts --M=192 --nodes=$N; done
~/Source/venv-1326t/bin/python rt_low12.py walk rtwalk/s3 3 3.05 3.037 3.028 3.02 3.0145 3.01 --M=192 --nodes=$N --kc=256 --exe=./rtl6L --threads=4 > rw3j.log 2>&1
echo "END rc $?" >> rw3j.log
