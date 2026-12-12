#!/bin/bash
# runs D 3.5 then D 3.475 (M 256 -> 320, the D 3.425 recipe) once unit i1231v (D 3.15 M 512) has ended
until ! systemctl --user is-active -q i1231v; do sleep 30; done
R=$HOME/Source/choptuik-large-d-raw/I1231-dh610
bash $R/tools/run_lift.sh 3.5 320 lift1231_D3.5000_M256.npz lift1231w 10800
bash $R/tools/run_lift.sh 3.475 320 lift1231_D3.4750_M256.npz lift1231x 10800
