#!/bin/zsh
# runs 5 and 6: the tau control and a plain run at 88502663
D=$(cd "$(dirname "$0")" && pwd)
R=${1:-88502663}
zsh $D/run_1040.sh run5_tau $R --reps=2 --threads=4 --mutate=tau
zsh $D/run_1040.sh run6_plain $R --reps=5 --threads=4
echo done >> $D/runs_rev2.done
