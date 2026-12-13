#!/bin/bash
# three rounds, main then branch then branch then main alternating, D 300 all forms and D 2000 relaxed; D 2000 naive in round 1
S=<scratch>
cd $S/hp || exit 1
export HP_EXACT_RECIP=1 OPENBLAS_NUM_THREADS=1
mkdir -p $S/hp/fs_time
for r in 1 2 3; do
  if [ $r = 2 ]; then order="br main"; else order="main br"; fi
  for b in $order; do
    v=refs-venv; [ $b = br ] && v=fs-venv
    echo "round $r $b load $(sysctl -n vm.loadavg)"
    $S/$v/bin/python -I -u fs_compare.py save $S/hp-wsum/hp $S/hp/fs_state/D300_full_base.npz $S/hp/fs_time/${b}_D300_$r.npz --reps 2 | grep -v '^hpkernel'
    only=mob1; [ $r = 1 ] && only=mob0,mob1
    $S/$v/bin/python -I -u fs_compare.py save $S/hp-wsum/hp $S/hp/fs_state/D2000_step.npz $S/hp/fs_time/${b}_D2000_$r.npz --reps 1 --only $only | grep -v '^hpkernel'
  done
done
