#!/bin/bash
# fd.sh : the 24 central-difference points of certify_M2_fd.py at the s2b centre, 3 at a time
source /home/nathan/Source/out-360s5/env.sh
mkdir -p $OUT/fd
one() {
  K=$1; S=$2; D=$3
  f=$OUT/fd/M5_k${K}_s${S}.json
  [ -s $f ] && exit 0
  $PY certify_M2_fd.py run 5 --centre=data/A_M_refine_M5_s2b.json --use_out --k=$K --s=$S --delta=$D --out=$f
}
export -f one; export PY OUT
for K in 0 1 2 3 4 5; do
  case $K in 0|1) D=${FD01:-1e-10};; 2|3) D=${FD23:-1e-19};; *) D=${FD45:-1e-22};; esac
  for S in 1 -1 2 -2; do echo "$K $S $D"; done
done | xargs -P 3 -L 1 bash -c 'one $0 $1 $2'
