#!/bin/zsh
# runs 0 and 1: the check of 733c7da8 unchanged
D=$(cd "$(dirname "$0")" && pwd)
zsh $D/run_1040.sh run0_plain 733c7da8 --reps=3 --threads=4
zsh $D/run_1040.sh run0_drop 733c7da8 --reps=2 --threads=4 --mutate=drop
zsh $D/run_1040.sh run1_reps10 733c7da8 --reps=10 --threads=4
echo done >> $D/runs_base.done
