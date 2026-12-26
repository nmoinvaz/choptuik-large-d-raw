# lane57.sh: solution 3 at D 3.0021 on 256 points with rtl10, after the second setting at D 3.004; the predicting states are those on 192 points put on 256
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; P=~/Source/venv-1326t/bin/python; w=rtwalk/s3
~/.local/bin/wait-arriba log --pattern "D 3.004 nodes|^END" --existing --interval 1s --timeout 40m nodes12.log > /dev/null 2>&1
a=$(pgrep -f "bash lane56.sh"); b=$(pgrep -P $a); c=$(pgrep -P $b); echo "end $a $b $c" > lane57.log; kill $a $b $c
echo "END rc stopped by lane57 before D 3.008" >> nodes12.log
$P - >> lane57.log 2>&1 <<'PY'
import os, rt_low15 as r
kw = dict(exe="./rtl10", threads=4, out="rtwalk/s3")
os.makedirs("rtwalk/s3/M256", exist_ok=True)
for d, p in r.states("rtwalk/s3", 192)[:10]: r.regrid(kw, p, f"rtwalk/s3/M256/{os.path.basename(p)}", 256, r.NODES[256]); print(d, "on 256")
PY
$P rt_low15.py walk $w 3 3.0021 --M=256 --kc=320 --exe=./rtl10 --threads=4 > rw3o.log 2>&1; echo "END rc $?" >> rw3o.log
