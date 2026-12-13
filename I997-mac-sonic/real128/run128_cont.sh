#!/bin/bash
{
# #997 (b): the M 128 warped continuation restarted from its own D 3.0425 solution, its own solutions as history (the
# first run's predictor mixed in hp's M 320 states resampled to M 128, which are not M 128 solutions, and its start at
# 3.042 had |F| 0.2)
cd /Users/nathan/Source/choptuik-lowd-sonic/solver/lowd_sonic
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/i1043/site
OUT=/Users/nathan/Source/raw-i997-live/I997-mac-sonic/real128
ST=$OUT/states_design
date -u '+start %Y-%m-%d %H:%M:%S UTC'
nice -n 10 /Users/nathan/venv-314/bin/python hybrid.py $OUT/m128_design_cont.jsonl --state $ST/hyb_D3.042500_M128.npz \
  --history $ST/hyb_D3.044000_M128.npz,$ST/hyb_D3.043500_M128.npz,$ST/hyb_D3.043000_M128.npz \
  --Ds 3.042,3.0415,3.041,3.0405,3.040 --warp $ST/phi.npy --kappa 1.0 --tol 1e-12 --it_max 16 --threads 4 \
  --jac band --rejac 1 --rejac_it 2 --save $OUT/states_design --time_cap 7200
echo "exit $?"
date -u '+end %Y-%m-%d %H:%M:%S UTC'
exit
}
