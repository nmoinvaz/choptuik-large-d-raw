# lane55.sh: after the kicks at D 3.0065: the second setting at D 3.005 with rtl9, the new program's comparison, then the walk below D 3.005 with it
cd ~/Source/out-rt3low; W=~/.local/bin/wait-arriba; P=~/Source/venv-1326t/bin/python; w=rtwalk/s3; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
$W log --pattern "^END" --existing --interval 1s --timeout 3h nodes10.log > /dev/null 2>&1
kid=$(pgrep -P 21792); kill 21792 $kid
[ -x rtl10 ] || $W file --timeout 1h rtl10 > /dev/null 2>&1
{ echo "rtl10 $(shasum -a 256 rtl10 | cut -c1-16)"; ./rtl10 newton $w/M192/pre_3.01.rts ten_3.01.rts $(head -1 $w/M192/3.01.log | sed "s/.*rts.new //"); echo "END rc $?"; } > ten.log 2>&1
a=$(grep "^SOLVED" ten.log | sed 's/.*Delta \([0-9.]*\) M.*/\1/'); b=$(grep "^SOLVED" bits.log | sed 's/.*Delta \([0-9.]*\) M.*/\1/')
$P -c "import sys; from decimal import Decimal as D; d=abs(D('$a')-D('$b')); print('off by', d); sys.exit(not d < D('1e-14'))" > ten_cmp.log 2>&1 || { echo "END refused" >> ten_cmp.log; exit 1; }
$P rt_low15.py walk $w 3 3.004 3.0032 3.0026 3.0021 3.0017 --M=192 --nodes=$N --kc=256 --exe=./rtl10 --threads=4 > rw3n.log 2>&1; echo "END rc $?" >> rw3n.log
