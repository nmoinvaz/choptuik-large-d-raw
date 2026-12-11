#!/bin/bash
# #1153 D 3.010875: the M 384 seed with the kernel's own plan on every segment (F539), then its two controls.
cd $HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875 || exit 1
P=$HOME/Source/venv-1153/bin/python3
nice -n 10 $P -I plan_all.py nh310875_it2_D3.010875_M384stored.npz nh310875_it2_D3.010875_M384.npz --threads 4 > plan384.out 2>&1; echo "rc $?" >> plan384.out
nice -n 10 $P -I plan_all.py nh310875_it2_D3.010875_M384stored.npz /tmp/plan384_ctl_stored.npz --threads 4 --mutate=stored > plan384_ctl_stored.out 2>&1; echo "rc $?" >> plan384_ctl_stored.out
nice -n 10 $P -I plan_all.py nh310875_it2_D3.010875_M384stored.npz /tmp/plan384_ctl_valley.npz --threads 4 --mutate=valley > plan384_ctl_valley.out 2>&1; echo "rc $?" >> plan384_ctl_valley.out
