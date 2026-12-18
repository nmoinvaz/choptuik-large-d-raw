#!/bin/bash
# the 32 finite-difference points of certify_M2_fd.py at M = 7 in LANES parallel lanes (this Mac: 2), 900 s cap each
# delta: 1e-10 outer (k 0, 1); 1e-25, 1e-27, 1e-28 for harmonics 3, 5, 7 (raw jump change about 1e-6 per delta)
set -u
SRC=$1; OUT=$2; LANES=${3:-2}; PY=${PY:-python3}
cd "$SRC"
delta() { case $1 in 0|1) echo 1e-10;; 2|3) echo 1e-25;; 4|5) echo 1e-27;; 6|7) echo 1e-28;; esac; }
jobs=()
for k in 0 1 2 3 4 5 6 7; do for s in 2 -2 1 -1; do
  [ -s "$OUT/fd/M7_k${k}_s${s}.json" ] || jobs+=("$k $s")
done; done
lane() {
  local L=$1 i=0
  for j in "${jobs[@]}"; do
    if [ $((i % LANES)) -eq "$L" ]; then
      set -- $j
      nice -n 10 gtimeout 900 $PY certify_M2_fd.py run 7 --centre=data/M7_zero_mp_check.json --k=$1 --s=$2 \
        --delta=$(delta $1) --out="$OUT/fd/M7_k${1}_s${2}.json" >> "$OUT/logs/fd_lane$L.log" 2>&1
      echo "exit $? k=$1 s=$2 $(date -u '+%H:%M:%S')" >> "$OUT/logs/fd_lane$L.log"
    fi
    i=$((i + 1))
  done
}
for L in $(seq 0 $((LANES - 1))); do lane $L & done
wait
echo "fd lanes done $(date -u '+%H:%M:%S')"
