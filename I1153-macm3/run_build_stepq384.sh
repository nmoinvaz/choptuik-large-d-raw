#!/bin/bash
# #1153 D 3.020 at M 384: the march's build (new h and plan at the predicted state) from 3.022, 3.024, 3.026. t5's order 2026-12-09.
set -uo pipefail
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
caffeinate -is nice -n 10 python i1153/march_rn.py --build /Users/nathan/Source/choptuik-large-d-raw-i1153/I1153-macm3/stepq384 /Users/nathan/Source/choptuik-large-d-raw-push/I1153-dh610/rn384/rn384_D3.0220_M384_fail.npz /Users/nathan/Source/choptuik-large-d-raw-i1153/I1153-macm3/rn/rn384_D3.0240_M384.npz /Users/nathan/Source/choptuik-large-d-raw-push/I1153-dh610/rn384/rn384_D3.0260_M384_fail.npz 3.020 --tag rq384 --threads 8 --eps0 5e-4 --kmax 80 --refs /Users/nathan/Source/choptuik-large-d-raw-push >> /Users/nathan/Source/choptuik-large-d-raw-i1153/I1153-macm3/stepq384_build.log 2>&1
echo "rc $?" > /Users/nathan/Source/choptuik-large-d-raw-i1153/I1153-macm3/stepq384_build.exit
