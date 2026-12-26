# lane53.sh: solution 3 after D 3.005: the faster program rtl9 (merge/rt-fast fa05f41b9) checked byte for byte at D 3.01, the kicks at D 3.0065, the second setting at D 3.005, the walk on
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; P=~/Source/venv-1326t/bin/python; w=rtwalk/s3; N=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915
~/.local/bin/wait-arriba log --pattern "D 3.005|^END" --existing --interval 1s --timeout 2h rw3m.log > /dev/null 2>&1
kid=$(pgrep -P $1); kill $1 $kid
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 2h ~/Source/out-lowd/buildmm.log > /dev/null 2>&1
cp ~/Source/out-lowd/target/release/rtshoot rtl9 || exit 1
{ echo "rtl9 $(shasum -a 256 rtl9 | cut -c1-16)"; ./rtl9 newton $w/M192/pre_3.01.rts bits_3.01.rts $(head -1 $w/M192/3.01.log | sed "s/.*rts.new //"); echo "END rc $?"; cmp bits_3.01.rts $w/M192/3.01.rts; echo "cmp rc $?"; } > bits.log 2>&1
tail -1 bits.log | grep -q "cmp rc 0" || exit 1
bash kick3.sh
grep -q "D 3.005: Delta" rw3m.log && $P rt_low15.py nodes $w 3 3.005 --kc=384 --exe=./rtl9 --threads=4 > nodes10.log 2>&1; echo "END rc $?" >> nodes10.log
$P rt_low15.py walk $w 3 3.004 3.0032 3.0026 3.0021 3.0017 --M=192 --nodes=$N --kc=256 --exe=./rtl9 --threads=4 > rw3n.log 2>&1; echo "END rc $?" >> rw3n.log
