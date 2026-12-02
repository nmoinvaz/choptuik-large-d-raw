#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
D=scratch1135/route3d
date -u '+start %Y-%m-%d %H:%M:%S'
/usr/bin/time -p nice -n 10 gtimeout 1500 lake env lean review/Axioms1135zk.lean > $D/ax_zk.log 2>&1
echo "axioms exit $?"
python3 $D/axcheck.py review/Axioms1135zk.lean $D/ax_zk.log; echo "axcheck exit $?"
for s in zk zl zm zn zo; do
  date -u "+$s start %H:%M:%S"
  /usr/bin/time -p nice -n 10 gtimeout 1500 lake env lean review/MustFail1135$s.lean > $D/mf_$s.log 2>&1
  echo "$s exit $?"
  grep -c ": error" $D/mf_$s.log
  python3 scratch1135/rj/perbreak.py $s $D/mf_$s.log; echo "$s perbreak exit $?"
  grep -E "^(real|user|sys)" $D/mf_$s.log | tr '\n' ' '; echo
done
date -u '+end %Y-%m-%d %H:%M:%S'
exit
}
