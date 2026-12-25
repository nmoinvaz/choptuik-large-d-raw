#!/bin/bash
# the reduction's controls on the M 32 state with harmonics to 17 free
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof
for c in ${CTL:-shift=0.01 mutate=left}; do
  ./hp.sh ladder_reduce.py pilot/lr46/m32_h17.npz pilot/lr46/ctl_${c%%=*}.npz --D=46 --kf=17 --ks=500 --tail=15 --quot=pilot/lr46/quot.json --threads=1 --$c --ref=1.878499437989450 --ref_tol=1e-9
  echo "control $c exit $?"
done
