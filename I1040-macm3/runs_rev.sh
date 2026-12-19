#!/bin/zsh
# runs 2-4: the revised check (wip/i1040-timing ec53f2c7)
D=$(cd "$(dirname "$0")" && pwd)
R=${1:-ec53f2c7}
zsh $D/run_1040.sh run2_plain_a $R --reps=5 --threads=4
zsh $D/run_1040.sh run2_plain_b $R --reps=5 --threads=4
zsh $D/run_1040.sh run2_plain_c $R --reps=5 --threads=4
zsh $D/run_1040.sh run3_drop $R --reps=2 --threads=4 --mutate=drop
zsh $D/run_1040.sh run4_fill $R --reps=2 --threads=4 --mutate=fill
echo done >> $D/runs_rev.done
