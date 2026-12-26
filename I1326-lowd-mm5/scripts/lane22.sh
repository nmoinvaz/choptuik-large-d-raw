# lane22.sh: solution 3's second settings on one size more points, then the smallest singular value with exact factors at solved states of solution 3
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern '^END21' --existing --interval 2s --timeout 1h cone/full_all.log > /dev/null
$PY rt_low8.py nodes rtwalk/s3 3 4.34 5.4 6.7 4 --up=1 --exe=./rtl4L --threads=4 > nodes2.log 2>&1; echo "END rc $?" >> nodes2.log
mkdir -p sigma
one() { nice -n 8 ./rtl4L newton $2 sigma/$1.rts --kc=120 --ks=240 --weak=$3 --noise=1 --iter=1 > sigma/$1.log 2>&1; echo "$1 $(grep -o 'weak of sigma [^ ]* up, next [^;]*' sigma/$1.log)" >> sigma/all.log; }
one s3_9.1_48 rtwalk/s3/M48/9.1.rts 130; one s3_7.9_48 rtwalk/s3/M48/7.9.rts 130; one s3_7_48 rtwalk/s3/M48/7.rts 130; one s3_7.9_64 rtwalk/s3/fine64/7.9.rts 160; one s3_6_64 rtwalk/s3/M64/6.rts 160; one s3_5_64 rtwalk/s3/M64/5.rts 160
echo END >> sigma/all.log
