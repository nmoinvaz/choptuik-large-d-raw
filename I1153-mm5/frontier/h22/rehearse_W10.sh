#!/bin/bash
# rehearsal of lane B's built start on a finished point: W10's start from W8, W7, W6, W5 (1 thread, nice 19), then its distance to the converged W10 once W10 is done
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; T="$HOME/Source/venv-1274/bin/python -I $H/lane_tools.py"
OUT=$H/rehearse_W10
Z1=$($T npz 9); Z2=$($T npz 8); Z3=$($T npz 7); Z4=$($T npz 6)
BNICE=19 bash $H/build_start.sh $OUT nh31059375h22wb 3.01059375 $Z1 $Z2 $Z3 $Z4 1
echo "rehearsal rc $?"
