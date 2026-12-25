#!/bin/bash
# sixth_grid.py on the stored D 46 state on 48 points: must give the stored Delta to 1e-12; --mutate=ties must move it
. /home/nathan/Source/out-1326s5/env.sh
cd $O/sg
echo "sg test start $(date -u '+%F %T')"
run sixth_grid.py $O/in/grid_5/D46.npz $O/sg/D46_chk.npz --M 48 --kf 5 --threads 2 --ks 500 --allow_unraw > D46_chk.log 2>&1
echo "plain exit $? $(date -u '+%F %T')"
run sixth_grid.py $O/in/grid_5/D46.npz $O/sg/D46_mut.npz --M 48 --kf 5 --threads 2 --ks 500 --mutate ties --allow_unraw > D46_mut.log 2>&1
echo "ties exit $? $(date -u '+%F %T')"
