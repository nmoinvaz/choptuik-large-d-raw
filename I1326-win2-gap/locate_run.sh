#!/bin/bash
# third_zero.py locate at rho 0.12 and 0.10 in every ZERO cell that has no located zero, from the nearest record
. /d/choptuik-gapcount-out/env.sh
cd $SRC
$PY gap_count.py zeros --dir=$OUT --todo=$OUT/todo.txt
while read -r g A w f; do
  radii="0.12 0.10"; [ "$g" = 2 ] && radii="0.15 0.12"
  for rho in $radii; do
    d=$OUT/gap$g/zero_${A}_${w}_r$rho
    echo "== gap $g locate ($A, $w) rho $rho $(date -u +%H:%M:%S)"
    $PY third_zero.py locate --start=$A,$w --from=$f --dir=$d --iters=14 --hA=2e-3 --hw=1e-3 --rho=$rho $TUNE < /dev/null
    echo "exit $?"
  done
done < $OUT/todo.txt
echo "== done $(date -u +%H:%M:%S)"
