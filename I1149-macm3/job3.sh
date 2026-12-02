#!/bin/bash
# #1149 on macm3, timing round 3: round 2's steps drifted from 14.7 s to 24.9 s within one build (heat or P/E-core
# placement on this fanless 4P+4E machine), so each run here starts after a 300 s rest, alternating new, old, new, old,
# new, old. Load and pmset's thermal notes are logged before each run; then the bits of every run against job.sh's old.
{
R=$HOME/Source/i1149; O=$HOME/Source/raw-i1149/I1149-macm3
OLDPY=$HOME/Source/venv-macm3-1058b/bin/python; OLDHP=$HOME/Source/choptuik-large-d-1058b/hp
NEWPY=$HOME/Source/choptuik-large-d/.venv/bin/python; NEWHP=$R/main/hp
NEWPP=$HOME/Source/i1145/site:$HOME/Source/i1145/site_md6
export OPENBLAS_NUM_THREADS=1 HP_TEAM=1 PYTHONFAULTHANDLER=1
ex() { echo "1149 $1 $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> $O/exits.txt; }
ts() { perl -MTime::HiRes=time -ne 'printf "%.3f %s", time, $_'; }
IN=$R/in/T79-win_down_D6.7500.npz
run() {  # tag python hpdir pythonpath
  sleep 300
  ex "$1 start after 300 s rest, load $(sysctl -n vm.loadavg), therm: $(pmset -g therm | tr '\n' ' ')"
  cd $3 || exit 9
  local t0=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  PYTHONPATH=$4 nice -n 10 $2 -u relayout.py $IN $O/$1_m64_D6.7500.npz --M 64 --kc 60 --ks 100 --threads 4 2>&1 | ts > $O/$1_m64_D6.7500.log
  local rc=${PIPESTATUS[0]}
  local t1=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  echo "wall $(perl -e "printf '%.3f', $t1 - $t0") s, process start $t0, end $t1" >> $O/$1_m64_D6.7500.log
  ex "$1 relayout D 6.75 M 64 exit $rc (must be 0), load $(sysctl -n vm.loadavg)"
  [ $rc = 0 ] || { ex "stop"; exit 1; }
}
ex "round 3 start"
run r3new1 $NEWPY $NEWHP $NEWPP
run r3old1 $OLDPY $OLDHP ""
run r3new2 $NEWPY $NEWHP $NEWPP
run r3old2 $OLDPY $OLDHP ""
run r3new3 $NEWPY $NEWHP $NEWPP
run r3old3 $OLDPY $OLDHP ""
cd $O && $NEWPY -I $O/bitcmp.py $O/old_m64_D6.7500.npz $O/r3new1_m64_D6.7500.npz $O/r3old1_m64_D6.7500.npz \
  $O/r3new2_m64_D6.7500.npz $O/r3old2_m64_D6.7500.npz $O/r3new3_m64_D6.7500.npz $O/r3old3_m64_D6.7500.npz --noref > $O/bitcmp3.txt 2>&1
ex "bitcmp round 3 exit $? (0: every run equal bit for bit to the first old run)"
ex "round 3 done"
exit
}
