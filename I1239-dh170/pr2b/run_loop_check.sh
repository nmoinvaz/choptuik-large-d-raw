#!/bin/bash
# loop_check.py on the build of 33e880646 (wip/i1239-newton-loop-gcr): the check (16 cases), then its three controls (each must exit 1). nice -n 10 bash run_loop_check.sh
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
V=/home/nathan/Source/venv-1239c
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-1239c/hp || exit 9
[ -e "$OUT/loop_check.log" ] && { echo "loop_check.log exists"; exit 9; }
run() { # name, expected-note, args...
  n=$1; note=$2; shift 2
  date -u '+%F %T UTC start' > "$OUT/$n.log"
  python loop_check.py --threads=8 "$@" >> "$OUT/$n.log" 2>&1; echo "$n $? $note" >> "$OUT/exit_codes.txt"
  date -u '+%F %T UTC end' >> "$OUT/$n.log"
}
run loop_check "(must be 0)"
run loop_mutate_jvp "(must be 1)" --cases=f64g,f64gfar --mutate=jvp
run loop_mutate_ulp "(must be 1)" --cases=dd4retry --mutate=ulp
run loop_mutate_armijo "(must be 1)" --cases=stall --mutate=armijo
touch "$OUT/done"
