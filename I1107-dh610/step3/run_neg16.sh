#!/bin/bash
# #1107 step 2 at n < 0 (amendment 3): M 16 at jP 11 and jP 9, each with 2 processes. Seed with hp's states (D 30 from
# hp/data, D 67.8 to 173.5 from raw T73, T75, T138-win2, extracted into ~/i1107-in by run_hp16.sh); jump to
# e = -1/124 (n = -124, between resonances); fixed-e march to e = -0.03; bar 4's solves at -0.02, -0.025, -0.03 and
# bar 5's control at -0.02; the march on to -0.065 with the turn.
{
cd /home/nathan/Source/choptuik-1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step3
IN=/home/nathan/i1107-in
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p $O
git log --oneline -1 > $O/code.txt
LIST=hp/data/modecount_state_D30.0688_M48.npz
for b in pin7_D67.7676.npz pin7_D70.6318.npz anm_pin3_D74.0000.npz anm_pin3_D80.0000.npz anm_pin3_D90.0000.npz \
         anm_pin3_D100.0000.npz anm_pin3_D112.0000.npz anm_pin3_D125.0000.npz anm_pin3_D150.0000.npz \
         anm_pin3_D173.5000.npz; do
  LIST="$LIST,$IN/$b"
done
C="--procs 2 --it 12 --tol 1e-24"
for J in 11 9; do
  (
    R=$O/neg16j$J
    $PY hp/i1107/negn_march.py seed $R --state $LIST --M 16 --jP $J --kc 260 --ks 200 --xm 0.21875 --xh 0.6875 \
      --nsteps 12 --kt 80 > $R.log 2>&1 || exit 1
    $PY hp/i1107/negn_march.py jump $R --e -0.008064516129032258 --deg 6 --src hpraw $C >> $R.log 2>&1 || exit 1
    $PY hp/i1107/negn_march.py fix $R --e_stop -0.03 --de 1e-3 --de_min 1e-6 --de_max 5e-3 --pdeg 3 \
      --src jump,hpraw --tag fix1 $C --facc 1e-16 --steps 200 >> $R.log 2>&1
    echo "exit fix1 $?" >> $R.log
    for E in -0.02 -0.025 -0.03; do
      $PY hp/i1107/negn_march.py at $R --e $E --src fix1 $C >> $R.log 2>&1
      echo "exit at $E $?" >> $R.log
    done
    $PY hp/i1107/negn_march.py at $R --e -0.02 --src fix1 --mutate coupling $C >> $R.log 2>&1
    echo "exit at -0.02 coupling $?" >> $R.log
    $PY hp/i1107/negn_march.py fix $R --e_stop -0.065 --de 1e-3 --de_min 1e-6 --de_max 5e-3 --pdeg 3 \
      --src fix1,jump --tag fix2 --turn $C --facc 1e-16 --steps 200 >> $R.log 2>&1
    echo "exit fix2 $?" >> $R.log
  ) &
done
wait
exit
}
