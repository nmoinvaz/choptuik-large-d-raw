#!/bin/bash
# #1107: seeds for the mixed solver at n ~ -40 (proposal of 2026-12-03 06:15): the double-double family with Delta
# pinned to #1098's series, from fix320/fix3_0001 (n = -55.9) to e = -0.0255 at ks 320 (negn_pin.py, 2 processes).
# Delta here is the series, an input: these are starts, not results.
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/pin320
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p $O/pts || exit 1
cp $S/fix320/config.json $O/config.json
cp $S/fix320/pts/fix3_0001_z0.npz $O/pts/
git log --oneline -1 > $O/code.txt
nice -n 10 $PY negn_pin.py $O --series $S/qd/real_D16x.json --src fix3 --e0 -0.01789 --e_stop -0.0255 --de 2.5e-3 \
  --pin0 --vis_bar 1 --procs 2 --tag pin > $O/pin.log 2>&1
echo "pin320 exit $? $(date -u '+%Y-%m-%d %H:%M')" >> $S/qd/checks.txt
exit
}
