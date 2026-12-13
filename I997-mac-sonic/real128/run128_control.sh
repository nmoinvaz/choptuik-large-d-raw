#!/bin/bash
{
# #997 (b) control at M 128: the same solve on hp's own curves (--warp none) from the warped run's D 3.0435 solution;
# it must converge above the closing and fail below it (D 3.043)
cd /Users/nathan/Source/choptuik-lowd-sonic/solver/lowd_sonic
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/i1043/site
OUT=/Users/nathan/Source/raw-i997-live/I997-mac-sonic/real128
ST=$OUT/states_design
date -u '+start %Y-%m-%d %H:%M:%S UTC'
nice -n 10 /Users/nathan/venv-314/bin/python hybrid.py $OUT/m128_none.jsonl --state $ST/hyb_D3.043500_M128.npz \
  --history $ST/hyb_D3.045000_M128.npz,$ST/hyb_D3.044000_M128.npz \
  --Ds 3.0435,3.043 --warp none --kappa 1.0 --tol 1e-12 --it_max 16 --threads 4 \
  --jac band --rejac 1 --rejac_it 2 --save $OUT/states_none --time_cap 5400
echo "exit $?"
date -u '+end %Y-%m-%d %H:%M:%S UTC'
exit
}
