# lane38.sh: the states written while the disk was nearly full, read back; then other nodes at D 3.037 on 192 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python; W=rtwalk/s3
for f in $W/M192/3.043256.rts $W/M192/3.037.rts $W/fine96/4.05.rts $W/fine96/4.1.rts kick/3.067_1e-5.rts kick/3.067_1e-3.rts; do
  $PY - $f <<'P'
import sys
t = open(sys.argv[1]).read(); s = t.splitlines()
i = next(k for k, l in enumerate(s) if l.startswith("n ")); L = int(s[i].split()[1]); p = int(next(l for l in s if l.startswith("parts ")).split()[1])
ok = len(s) == i + 1 + L and t.endswith("\n") and all(len(l.split()) == p and all(len(w) == 16 for w in l.split()) for l in s[i + 1:])
print(sys.argv[1], len(t), "bytes", L, "values of", p, "parts:", "whole" if ok else "CUT")
P
  ./rtl6L resid $f --kc=256 | grep -E "phase|constraint"
done > readback.log 2>&1
echo "END rc $?" >> readback.log
[ $(df -m /System/Volumes/Data | awk 'END{print $4}') -gt 500 ] && $PY rt_low14.py nodes $W 3 3.037 --kc=288 --exe=./rtl6L --threads=4 > nodes5.log 2>&1; echo "END rc $?" >> nodes5.log
