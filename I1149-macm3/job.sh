#!/bin/bash
# #1149 on macm3: D 6.75's stored M 64 relayout (I775-win) timed on the old kernel once and main's twice, the bits
# compared, then the new point D 6.875 at M 48, 64 and 80 on main. 4 threads, nice 10, HP_TEAM=1 (inert on this path).
{
R=$HOME/Source/i1149; O=$HOME/Source/raw-i1149/I1149-macm3; mkdir -p $O
OLDPY=$HOME/Source/venv-macm3-1058b/bin/python; OLDHP=$HOME/Source/choptuik-large-d-1058b/hp
NEWPY=$HOME/Source/choptuik-large-d/.venv/bin/python; NEWHP=$R/main/hp
NEWPP=$HOME/Source/i1145/site:$HOME/Source/i1145/site_md6
export OPENBLAS_NUM_THREADS=1 HP_TEAM=1 PYTHONFAULTHANDLER=1
ex() { echo "1149 $1 $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> $O/exits.txt; }
ts() { perl -MTime::HiRes=time -ne 'printf "%.3f %s", time, $_'; }
ex "start on $(hostname), $(sysctl -n hw.ncpu) cpus, load $(sysctl -n vm.loadavg)"
ex "old: $(git -C $OLDHP log -1 --format='%h %cs') $($OLDPY -c 'import hpkernel, os, time; f = hpkernel._hpkernel.__file__; print(f, time.strftime("%Y-%m-%d %H:%M", time.gmtime(os.path.getmtime(f))))')"
ex "new: $(git -C $NEWHP log -1 --format='%h %cs') $(PYTHONPATH=$NEWPP $NEWPY -c 'import hpkernel, multidouble, os, time; f = hpkernel._hpkernel.__file__; print(f, time.strftime("%Y-%m-%d %H:%M", time.gmtime(os.path.getmtime(f))), multidouble.__file__)')"
IN=$R/in/T79-win_down_D6.7500.npz
run() {  # tag python hpdir pythonpath
  cd $3 || exit 9
  local t0=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  PYTHONPATH=$4 nice -n 10 $2 -u relayout.py $IN $O/$1_m64_D6.7500.npz --M 64 --kc 60 --ks 100 --threads 4 2>&1 | ts > $O/$1_m64_D6.7500.log
  local rc=${PIPESTATUS[0]}
  local t1=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
  echo "wall $(perl -e "printf '%.3f', $t1 - $t0") s, process start $t0, end $t1" >> $O/$1_m64_D6.7500.log
  ex "$1 relayout D 6.75 M 64 exit $rc (must be 0)"
  [ $rc = 0 ] || { ex "stop"; exit 1; }
}
run old $OLDPY $OLDHP ""
run new1 $NEWPY $NEWHP $NEWPP
run new2 $NEWPY $NEWHP $NEWPP
cd $O && $NEWPY -I $O/bitcmp.py $O/old_m64_D6.7500.npz $O/new1_m64_D6.7500.npz $O/new2_m64_D6.7500.npz $R/in/I775-win_m64_D6.7500.npz > $O/bitcmp.txt 2>&1
ex "bitcmp exit $? (0: old, new1 and new2 equal bit for bit)"
$NEWPY -I $O/bitcmp.py $O/old_m64_D6.7500.npz $O/new1_m64_D6.7500.npz --mutate > $O/bitcmp_mutate.txt 2>&1
ex "bitcmp --mutate exit $? (must be 1)"
cd $NEWHP || exit 9
H=$R/in/T79-win_down_D6.2500.npz,$R/in/T79-win_down_D6.5000.npz,$R/in/T79-win_down_D7.0000.npz
PYTHONPATH=$NEWPP nice -n 10 $NEWPY -u lowD_dd.py $O/d6875.jsonl --start $IN --D 6.875 --history $H --Ms 48,64,80 \
  --nodes 0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --kcs 60 --ks 100 --solver dn --threads 4 --tag i1149 2>&1 | ts > $O/d6875.log
rc=${PIPESTATUS[0]}
ex "lowD_dd D 6.875 M 48,64,80 exit $rc (must be 0)"
cp -p $NEWHP/data/lowD_states/i1149_* $O/ 2>/dev/null; ex "states copied: $(ls $O | grep -c '^i1149_')"
ex "all done"
exit
}
