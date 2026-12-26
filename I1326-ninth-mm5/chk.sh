# bash chk.sh: the ported solver against stored states, and the two controls
source ~/Source/out-1326n9/nenv.sh; S=$N/s; O2=~/Source/out-1326n9/chk; mkdir -p $O2; X=$B/ladder_newton_e
run() { nice -n 10 $X$4 $1 $O2/$2.txt $3 0 4 20 > $O2/$2.log 2>&1; echo "$2 exit $?  $(tail -2 $O2/$2.log | cut -c1-230)"; }
cat > $O2/cmp.py <<'PY'
import sys
from decimal import Decimal as D, getcontext
getcontext().prec = 90
for new, old in zip(sys.argv[1::2], sys.argv[2::2]):
    a, b = open(new).read().split(), open(old).read().split()
    x, y = [D(t) for t in a[3:]], [D(t) for t in b[3:]]
    print(new.rsplit('/', 1)[1], "M J", a[:2], b[:2], "omega diff %.1e" % abs(x[0] - y[0]), "largest diff %.1e" % max(abs(p - q) for p, q in zip(x, y)), "count", len(x), len(y))
PY
P33="nice -n 10 $P ladder_n.py from"
$P33 $S/acc/s5_D74_M29_J160.npz $O2/a.in --M=33 --J=160; run $O2/a.in s5_D74_M33 72
$P33 $S/r5/s5_D250_M25_J130.npz $O2/b.in --M=33 --J=130; run $O2/b.in s5_D250_M33 248
$P33 $S/up9/s9_D200_M17_J130.npz $O2/c.in --J=180; run $O2/c.in s9_D200_M17 198
run $O2/b.in mutate 248 _mut
LADDER_FAULT=2 nice -n 10 $X $O2/b.in $O2/fault2.txt 248 0 4 20 > $O2/fault2.log 2>&1; echo "fault2 exit $?  $(tail -3 $O2/fault2.log | cut -c1-200)"; ls $O2/fault2.txt $O2/mutate.txt 2>/dev/null
$PY $O2/cmp.py $O2/s5_D74_M33.txt $S/acc/s5_D74_M33_J160.txt $O2/s5_D250_M33.txt $S/r5/s5_D250_M33_J130.txt $O2/s9_D200_M17.txt $S/j9/up_J180.txt
echo CHK
