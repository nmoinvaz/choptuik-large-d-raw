#!/bin/bash
# usage: run.sh B_M3   (a stored M = 3 certificate B). The gslow_svd.py checks of the sprite's table, one log and one exit
# code each; wanted exit in the third column. From solver/proof of the port's worktree.
B3=$1
RAW=$HOME/Source/raw-i1162
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$HOME/Source/raw-i1162/I370-dh170/gslow
cd $HOME/Source/choptuik-370/solver/proof || exit 1
: > $OUT/exits.txt
run() {   # run NAME WANT ARGS...
  local n=$1 want=$2; shift 2
  OPENBLAS_NUM_THREADS=1 nice -n 10 "$PY" gslow_svd.py "$@" > $OUT/$n.log 2>&1
  local rc=$?
  echo "$n | $* | exit $rc (wanted $want) $([ $rc = $want ] && echo OK || echo UNEXPECTED)" >> $OUT/exits.txt
}
run planted_M3             0 --planted --M=3
run planted_M3_mut_plant   1 --planted --M=3 --mutate=plant
run planted_M5             0 --planted --M=5
run planted_M5_mut_plant   1 --planted --M=5 --mutate=plant
run planted_M5_rad1e-6     1 --planted --M=5 --plant-rad=1e-6
run M3_cert                0 --B=$B3 --bound=1.62 --attribute --top=9
run M3_cert_mut_gs         2 --B=$B3 --bound=1.62 --attribute --top=9 --mutate=gs
run M5_1e-16               0 --B=$RAW/I97-macm3/B_M5_sub1e-16.json --bound=1.28e3 --attribute
run M5_1e-16_mut_gs        2 --B=$RAW/I97-macm3/B_M5_sub1e-16.json --bound=1.28e3 --attribute --mutate=gs
run M5_1e-18               0 --B=$RAW/I103-macm3/B_M5_sub1e-18.json --bound=5.92
run M5_1e-18_top13         0 --B=$RAW/I103-macm3/B_M5_sub1e-18.json --bound=5.92 --top=13
run M5_1e-20w              0 --B=$RAW/I103-macm3/B_M5_sub1e-20w.json --bound=1.56 --attribute
run M5_1e-14               0 --B=$RAW/I97-macm3/B_M5_sub1e-14_verbose.json
run malformed              3 --B=$RAW/I97-macm3/lemma6a_M5_sub1e-16.json
echo done >> $OUT/exits.txt
