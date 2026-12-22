#!/bin/bash
# run.sh NAME L0 RADOPT   (RADOPT: none | --kappa1=... | --zb=...)   closure with --lip, then Lemma J
name=$1; L0=$2; rad=$3; out=$HOME/out366k
[ "$rad" = none ] && rad=""
cd $HOME/w366k/solver/proof
echo "start $(date -u '+%F %H:%M:%S')" > $out/$name.out
nice -n 10 ~/venv/bin/python b8m_lc.py 4 $L0 --rA=2e-6 --rW=2e-6 --lip --log=$out/$name.log --lipout=$out/${name}_lip.json $rad >> $out/$name.out 2>&1
rc=$?
echo "b8m_lc exit $rc $(date -u '+%F %H:%M:%S')" >> $out/$name.out
if [ $rc = 0 ]; then
  nice -n 10 ~/venv/bin/python b8m_lcj.py --log=$out/$name.log --L0=$L0 --json=$out/${name}_lcj.json $rad > $out/${name}_lcj.out 2>&1
  echo "b8m_lcj exit $? $(date -u '+%F %H:%M:%S')" >> $out/$name.out
fi
