# bench3.sh: double-double at D 10, 9.4 and 8.8 against the stored fixed-point states (start: the stored state with 6 powers fewer known)
cd ~/Source/out-lowd; export PATH=/opt/homebrew/bin:$PATH; L=bench3.log; date -u +%T > $L; PY=~/Source/venv-1326t/bin/python
$PY pad.py s3_D10_M41_J540.txt.gz s3_10.in 560; $PY pad.py s3_D9.4_M41_J640.txt.gz s3_9.4.in 660; $PY pad.py s3_D8.8_M41_J900.txt.gz s3_8.8.in 940
for x in "10 8" "9.4 7.4" "8.8 6.8"; do set -- $x
 nice -n 8 ./bin_dd s3_$1.in s3_$1_dd.txt $2 0 4 20 1e-9 > b_dd_$1.log 2>&1; echo "dd $1 rc $? $(date -u +%T) $(tail -1 b_dd_$1.log)" >> $L; grep "^it" b_dd_$1.log | cut -c1-250 >> $L
done
$PY - >> $L <<'P'
import math
for D in ("10","9.4","8.8"):
    try: w=float(open(f"s3_{D}_dd.txt").read().split()[3]); print(D, f"{2*math.pi/w:.13f}")
    except Exception as e: print(D, e)
P
echo END >> $L
