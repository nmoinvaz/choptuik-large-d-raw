#!/bin/bash
# #1107 amendment 11: jP 11's free march continued at ks 320 from its fix1 states (n = -84 to -59), toward e = -0.065
# with the turn; afterwards the tails and the ks-380 residual of every accepted point
{
cd /home/nathan/Source/choptuik-1107-frat || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/fix320
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p $O/pts || exit 1
$PY -c "import json; c = json.load(open('$S/neg16j11/config.json')); c['ks'] = 320; c['source'] = 'neg16j11 with ks 320'; json.dump(c, open('$O/config.json', 'w'))" || exit 1
for k in 3 4 5 6; do cp -n $S/neg16j11/pts/fix1_000${k}_z0.npz $O/pts/ || exit 1; done
git log --oneline -1 > $O/code.txt
nice -n 10 $PY hp/i1107/negn_march.py fix $O --src fix1 --e_stop -0.065 --de 1e-3 --pdeg 3 --turn --jstep 1e-8 \
  --facc 1e-16 --procs 2 --tag fix3 > $O/fix3.log 2>&1
echo "exit fix3 $?" >> $O/fix3.log
nice -n 10 $PY $S/pin/tails.py $O fix1,fix3,fix3-turn > $O/tails.txt 2>&1
for f in $O/pts/fix3_*_z0.npz; do nice -n 10 $PY $S/pin/ksdep.py $O $f 320,380; done > $O/ksdep.txt 2>&1
exit
}
