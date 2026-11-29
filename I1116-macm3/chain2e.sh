#!/bin/bash
# #1116 on macm3: is the 769-point jump at u_L 0.10 rounding or discretization? K35: E 64 at another shift (other LU
# rounding), E 56 (673 points), E 48 P 16 (785 points). After chain2d; chain3 waits for this too.
{
set -u
until grep -q "zeta done" ~/Source/i1116-work/out/kc55z/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2d.sh" > /dev/null; do sleep 30; done
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55d
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') chain2e, code $(git -C ~/Source/choptuik-i1116 log --oneline -1 | cut -c1-8)" >> $O/series.log
er() {  # tag E P sigma
  t=$1; echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 $4 \
    --E=$2 --P=$3 --uL=0.10 --K=60 --nev=4 --condensed=1 --out=$O/kc55d.jsonl --tag=$t > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
er u10_e64_s226 64 12 2.26
er u10_e56 56 12 2.2449
er u10_e48p16 48 16 2.2449
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') N tests done" >> $O/series.log
exit
}
