#!/bin/bash
# #1107: the discrepancy at e = -1/124 (n = -124) between the solve and #1098's series; the same jump at other x_m, jP
# and M. Inputs: hp's states (D 30 from hp/data; D 67.8-173.5 from raw T73, T75, T138-win2 by git show), resampled.
{
cd /Users/nathan/Source/choptuik-1107 || exit 1
O=/Users/nathan/Source/choptuik-large-d-raw-i1107/I1107-mac/step3/diag124
H=/private/tmp/claude-501/-Users-nathan-Source-choptuik-1107/efa9df70-4980-4a41-845d-f2d4b0f9a589/scratchpad/hpst
PY=/Users/nathan/venv-314/bin/python
git log --oneline -1 > $O/code.txt
LIST=hp/data/modecount_state_D30.0688_M48.npz
for b in pin7_D67.7676 pin7_D70.6318 anm_pin3_D74.0000 anm_pin3_D80.0000 anm_pin3_D90.0000 anm_pin3_D100.0000 \
         anm_pin3_D112.0000 anm_pin3_D125.0000 anm_pin3_D150.0000 anm_pin3_D173.5000; do
  LIST="$LIST,$H/$b.npz"
done
run() {  # name M jP xm nsteps
  R=$O/$1
  nice -n 10 $PY hp/i1107/negn_march.py seed $R --state $LIST --M $2 --jP $3 --kc 260 --ks 200 --xm $4 --xh 0.6875 \
    --nsteps $5 --kt 80 > $R.log 2>&1
  nice -n 10 $PY hp/i1107/negn_march.py jump $R --e -0.008064516129032258 --deg 6 --src hpraw --procs 2 --it 12 \
    --tol 1e-24 >> $R.log 2>&1
  echo "exit $?" >> $R.log
}
run m16j11 16 11 0.21875 12
run m16j11xm 16 11 0.1875 16
run m16j9 16 9 0.21875 12
run m20j11 20 11 0.21875 12
exit
}
