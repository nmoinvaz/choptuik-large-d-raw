#!/bin/bash
# #1220 on win2: the full solve's jump and ks gate from a stored chain state (form A, anm_pin3) instead of the degree-2 guess.
# usage: chain_start_1220.sh NAME D CHAIN_STATE GATE(1|0) THREADS     output: $RAWB/NAME (jump/ and run.log)
# The jump is ladder_new.sh's, with --states (form A) in place of --states_s; the gate is ladder_point2.sh's (KS0 as ladder_new.sh's).
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
NAME=$1; D=$2; ST=$3; GATE=${4:-1}; T=${5:-4}
HP=D:/choptuik-i1177/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe COMMIT=d40a9c62
RAWR=${RAWR:-C:/Users/nathan/Source/raw-i1177-win2/I1220-win2}
RAWB=${RAWB:-/c/Users/nathan/Source/raw-i1177-win2/I1220-win2}
O=$RAWR/$NAME; OB=$RAWB/$NAME
mkdir -p $OB/jump
export PYTHONDONTWRITEBYTECODE=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $OB/job.log; exit 9; }
[ "$(git hash-object $HP/ks_gate.py)" = "a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7" ] || { echo "ks_gate.py not 3b3bfc60's" >> $OB/job.log; exit 9; }
KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)")
A=$($PY -c "print(max(8.0, ($D - 2) / 400.0))")
KS0=$($PY -c "print(int(round(1.2 * ($D - 2), -1)))")
DMIN=$($PY -c "print(float('$D') - 1.5)"); DMAX=$($PY -c "print(float('$D') + 1.5)")
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, name $NAME, D $D, state $ST, threads $T, ks $KS, mob $A, gate $GATE (ks0 $KS0), HP $HP d40a9c62 + ks_gate 3b3bfc60" >> $OB/job.log
cd $HP || exit 1
t0=$(date +%s)
nice -n 10 timeout 20m $PY -u form_s.py jump $O/jump --D $D --states $ST --Dmin $DMIN --Dmax $DMAX --deg 0 --held 1 --mob $A --ks $KS --kc 146 \
  --delta fit --tol 1e-300 --it_max 12 --threads $T --commit $COMMIT > $OB/jump/jump.log 2>&1
rc=$?
echo "jump rc $rc, $(( $(date +%s) - t0 )) s" >> $OB/job.log
J=$OB/jump/jump_s_D$($PY -c "print(f'{float($D):.4f}')").npz
if [ "$GATE" = 1 ] && grep -q "^  converged" $OB/jump/jump.log && [ -s $J ]; then
  t1=$(date +%s)
  JW=$O/jump/jump_s_D$($PY -c "print(f'{float($D):.4f}')").npz
  $PY -u $HP/ks_gate.py $JW --bar 1e-64 --threads $T --down 1 --step 100 --ks0 $KS0 --tries 10 > $OB/jump/ks_gate.log 2>&1
  echo "ks gate rc $?, $(( $(date +%s) - t1 )) s: $(grep -E '^gate' $OB/jump/ks_gate.log | tail -1)" >> $OB/job.log
fi
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $OB/job.log
exit 0
}
