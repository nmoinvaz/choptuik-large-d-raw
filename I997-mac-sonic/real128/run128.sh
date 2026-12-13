#!/bin/bash
{
# #997 (b) real test at M 128 (hp's dense Jacobian path, so a fresh Jacobian at every D, below the closing too):
# hp's D 3.045 M 320 state resampled to M 128; WARP=design (the test) or none (the control, hp's curves)
WARP=${1:-design}
cd /Users/nathan/Source/choptuik-lowd-sonic/solver/lowd_sonic
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/i1043/site
OUT=/Users/nathan/Source/raw-i997-live/I997-mac-sonic/real128
date -u '+start %Y-%m-%d %H:%M:%S UTC'
nice -n 10 /Users/nathan/venv-314/bin/python hybrid.py $OUT/m128_$WARP.jsonl --state /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/sonic/states/lowDhm_x0.000157-0.975_D3.0450_M320.npz \
  --history /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/sonic/states/lowDhm_x0.000157-0.975_D3.0438_M320.npz,/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/sonic/states/lowD343_D3.0436_M320.npz,/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/sonic/states/lowD343_D3.043350_M320.npz,/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/sonic/states/lowD343_D3.043150_M320.npz \
  --drop_nodes 0.000313,0.16,0.3,0.5,0.7,0.9 --resample 128 --Ds 3.045,3.044,3.0435,3.043,3.0425,3.042,3.041,3.040 \
  --warp $WARP --eps0 2e-3 --kappa 1.0 --tol 1e-12 --it_max 16 --threads 4 --jac band --rejac 1 --rejac_it 2 \
  --save $OUT/states_$WARP --time_cap 10800
echo "exit $?"
date -u '+end %Y-%m-%d %H:%M:%S UTC'
exit
}
