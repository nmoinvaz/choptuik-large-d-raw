#!/bin/bash
# usage: run.sh WORKTREE RAWVIEW OUTDIR
# runs the report's err_scatter.py commands in order, one log and one exit-code file each
WT=$1; RAW=$2; OUT=$3
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT/logs"; : > "$OUT/commands.txt"
cd "$WT/hp" || exit 9
i=0
run() {  # name, args...
  i=$((i+1)); n=$(printf '%02d_%s' $i "$1"); shift
  s=$(date +%s)
  nice -n 10 "$PY" err_scatter.py "$@" > "$OUT/logs/$n.log" 2>&1; rc=$?
  echo $rc > "$OUT/logs/$n.rc"
  printf '%s | err_scatter.py %s | exit %s | %s s\n' "$n" "$*" "$rc" $(( $(date +%s) - s )) >> "$OUT/commands.txt"
}
run planted_200 planted --seeds=200
run planted_deg2 planted --seeds=60 --mutate=deg2
run planted_sign planted --seeds=60 --mutate=sign
run planted_dround planted --seeds=60 --mutate=dround
run table table --out=$OUT/logs/err_scatter_table.csv
run premise premise
run premise_decimal premise --mutate=decimal
run premise_old premise --mutate=old
run up6 up6
run up6_sign up6 --mutate=sign
run up6_err up6 --mutate=err
run causes causes "$RAW"
for m in err dround M F tail pin kt; do run causes_$m causes "$RAW" --mutate=$m; done
run up6_again up6
run premise_again premise
echo done >> "$OUT/commands.txt"
