#!/bin/bash
# #1223: every number in REPORT.md. Usage: run_all.sh RAW OUT   (RAW: a checkout of choptuik-large-d-raw holding the paths in
# paths_fetch.txt, I1146-mac, I1161-mm5, I1098-mac-a/ladder_records; OUT: an empty directory). Single process, nice 10, ~10 s.
RAW=$1; OUT=$2; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/venv/bin/python}
mkdir -p "$OUT/data" "$OUT/logs"
N="nice -n 10 $PY -I"
{
$N "$HERE/shifts.py" "$RAW" "$OUT/data/shifts_M48.csv" > "$OUT/logs/shifts.log" 2>&1; echo "shifts $?"
$N "$HERE/check_reader.py" "$OUT/data/shifts_M48.csv" "$RAW" > "$OUT/logs/check_reader.log" 2>&1; echo "check_reader $? (1 expected: one stale CSV row)"
$N "$HERE/shifts.py" "$RAW" "$OUT/data/shifts_M48_mut_carried.csv" --mutate=carried > "$OUT/logs/shifts_mutate_carried.log" 2>&1; echo "shifts --mutate=carried $?"
$N "$HERE/check_reader.py" "$OUT/data/shifts_M48_mut_carried.csv" "$RAW" > "$OUT/logs/check_reader_mutate_carried.log" 2>&1; echo "check_reader on the carried mutation $? (1 expected: the control fires)"
$N "$HERE/predict.py" planted > "$OUT/logs/planted.log" 2>&1; echo "planted $? (0 expected)"
for m in sign sign_last sign_p2 wrong; do
  $N "$HERE/predict.py" planted --mutate=$m > "$OUT/logs/planted_mutate_$m.log" 2>&1; echo "planted --mutate=$m $? (1 expected, except sign: 0, the control does not fire)"
done
$N "$HERE/predict.py" hindcast "$OUT/data/shifts_M48.csv" > "$OUT/logs/hindcast_D50000.log" 2>&1; echo "hindcast $?"
$N "$HERE/predict.py" hindcast "$OUT/data/shifts_M48.csv" --mutate=drop_last > "$OUT/logs/hindcast_drop_last.log" 2>&1; echo "hindcast --mutate=drop_last $? (0 expected)"
$N "$HERE/predict.py" predict "$OUT/data/shifts_M48.csv" > "$OUT/logs/predict_D100000.log" 2>&1; echo "predict $?"
$N "$HERE/extras.py" "$OUT/data/shifts_M48.csv" "$RAW" > "$OUT/logs/extras.md" 2> "$OUT/logs/extras.err"; echo "extras $?"
} > "$OUT/logs/exit_codes.txt"
$N "$HERE/margin.py" "$OUT/data/shifts_M48.csv" > "$OUT/logs/margin.log"; echo "margin $?" >> "$OUT/logs/exit_codes.txt"
cat "$OUT/logs/exit_codes.txt"
