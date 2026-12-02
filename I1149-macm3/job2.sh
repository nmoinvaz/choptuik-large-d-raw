#!/bin/bash
# #1149 on macm3, timing round 2: after job.sh ends and a 120 s rest, the D 6.75 M 64 relayout in the order old, new,
# new, old (ABBA, which cancels a linear drift such as heating), then the bits of every run against job.sh's old run.
{
R=$HOME/Source/i1149; O=$HOME/Source/raw-i1149/I1149-macm3
OLDPY=$HOME/Source/venv-macm3-1058b/bin/python; OLDHP=$HOME/Source/choptuik-large-d-1058b/hp
NEWPY=$HOME/Source/choptuik-large-d/.venv/bin/python; NEWHP=$R/main/hp
NEWPP=$HOME/Source/i1145/site:$HOME/Source/i1145/site_md6
export OPENBLAS_NUM_THREADS=1 HP_TEAM=1 PYTHONFAULTHANDLER=1
ex() { echo "1149 $1 $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> $O/exits.txt; }
ts() { perl -MTime::HiRes=time -ne 'printf "%.3f %s", time, $_'; }
n=0; until grep -q "^1149 all done" $O/exits.txt; do sleep 30; n=$((n+1)); [ $n -lt 360 ] || { ex "round 2: job.sh not done after 3 h, stop"; exit 1; }; done
sleep 120
ex "round 2 start, load $(sysctl -n vm.loadavg)"
IN=$R/in/T79-win_down_D6.7500.npz
run() {  # tag python hpdir pythonpath
  cd $3 || exit 9
  local t0=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  PYTHONPATH=$4 nice -n 10 $2 -u relayout.py $IN $O/$1_m64_D6.7500.npz --M 64 --kc 60 --ks 100 --threads 4 2>&1 | ts > $O/$1_m64_D6.7500.log
  local rc=${PIPESTATUS[0]}
  local t1=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  echo "wall $(perl -e "printf '%.3f', $t1 - $t0") s, process start $t0, end $t1" >> $O/$1_m64_D6.7500.log
  ex "$1 relayout D 6.75 M 64 exit $rc (must be 0), load $(sysctl -n vm.loadavg)"
  [ $rc = 0 ] || { ex "stop"; exit 1; }
}
run old2 $OLDPY $OLDHP ""
run new3 $NEWPY $NEWHP $NEWPP
run new4 $NEWPY $NEWHP $NEWPP
run old3 $OLDPY $OLDHP ""
cd $O && $NEWPY -I $O/bitcmp.py $O/old_m64_D6.7500.npz $O/old2_m64_D6.7500.npz $O/new3_m64_D6.7500.npz \
  $O/new4_m64_D6.7500.npz $O/old3_m64_D6.7500.npz --noref > $O/bitcmp2.txt 2>&1
ex "bitcmp round 2 exit $? (0: every run equal bit for bit to the first old run)"
ex "round 2 done"
exit
}
