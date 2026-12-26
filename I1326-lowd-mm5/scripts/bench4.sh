# bench4.sh: solution 4 at D 10 in double-double (J 920 and 1040), then one fixed-point step at solution 3, D 8.8, both on 4 threads
cd ~/Source/out-lowd; L=bench4.log; date -u +%T > $L; PY=~/Source/venv-1326t/bin/python
$PY pad.py s4_D10_M41_J920.in0 s4_10_920.in 920; $PY pad.py s4_D10_M41_J920.in0 s4_10_1040.in 1040
for J in 920 1040; do nice -n 8 ./bin_dd s4_10_$J.in s4_10_${J}_dd.txt 8 0 4 20 1e-9 > b_s4_$J.log 2>&1; echo "s4 D 10 J $J rc $? $(date -u +%T) $(tail -1 b_s4_$J.log)" >> $L; grep "^it" b_s4_$J.log | cut -c1-230 >> $L; done
$PY - >> $L <<'P'
import math
for J in (920, 1040):
    try: print("s4 D 10 J", J, f"{2*math.pi/float(open(f's4_10_{J}_dd.txt').read().split()[3]):.12f}")
    except Exception as e: print(J, repr(e))
P
nice -n 8 ./bin_base s3_8.8.in s3_8.8_base.txt 6.8 0 4 1 > b_base_8.8.log 2>&1; echo "base D 8.8 one step rc $? $(date -u +%T)" >> $L; grep "^it" b_base_8.8.log | cut -c1-230 >> $L
echo END >> $L
