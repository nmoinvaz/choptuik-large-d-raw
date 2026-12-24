#!/bin/bash
# the two tables and every check with its mutations, on the final grids; each output in check/, exit codes on stdout
. /d/choptuik-gapcount-out/env.sh
cd /d/choptuik-gapcount
C=$OUT/check
P=solver/inner_stokes
run() { n=$1; shift; "$@" > $C/$n.txt 2>&1; echo "$n exit $?: $(tail -n 1 $C/$n.txt)"; }
run cells        $PY $P/gap_count.py cells --dir=$OUT --csv=$P/data/gap_count_cells.csv
run cells_sheet  $PY $P/gap_count.py cells --dir=$OUT --mutate=sheet
run zeros        $PY $P/gap_count.py zeros --dir=$OUT --csv=$P/data/gap_count_zeros.csv --todo=$OUT/todo.txt
run selftest     $PY $P/gap_count.py selftest
run corners      $PY $P/gap_count.py selftest --mutate=corners
for k in known known015; do
  run $k         $PY $P/gap_count.py known --dir=$OUT/$k
  for m in noplant nozero place; do run ${k}_$m $PY $P/gap_count.py known --dir=$OUT/$k --mutate=$m; done
done
run join         $PY $P/gap_count.py join --dir=$OUT --stored=$REF
run join_sheet   $PY $P/gap_count.py join --dir=$OUT --stored=$REF --mutate=sheet
run noise        $PY $P/gap_count.py noise --dir=$OUT
run noise_noise  $PY $P/gap_count.py noise --dir=$OUT --mutate=noise
run radii        $PY $P/gap_count.py radii --dir=$OUT --gap=2 --other=$OUT/gap2_r012
run radii_plant  $PY $P/gap_count.py radii --dir=$OUT --gap=2 --other=$OUT/gap2_r012 --mutate=plant
run radii_same   $PY $P/gap_count.py radii --dir=$OUT --gap=2 --other=$OUT/gap2_r012 --mutate=same
run m5           $PY $P/gap_count_m5.py count --dir=$OUT --csv=$P/data/gap_count_m5.csv
run m5_noplant   $PY $P/gap_count_m5.py count --dir=$OUT --mutate=noplant
run m5_radii     $PY $P/gap_count_m5.py count --dir=$OUT --mutate=radii
echo "== checks done $(date -u +%H:%M:%S)"
