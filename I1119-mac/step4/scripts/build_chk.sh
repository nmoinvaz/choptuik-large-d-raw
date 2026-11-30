#!/bin/bash
# #1119 step 4: hp (cut 1, de60fa06) over multidouble release/5.1 + the review fixes (fix/dun-qun-review-5.1), to run
# jac_tangents_check.py and jet_by_order_check.py on it. dev-o1, python feature, behind the Mac's shared cargo lock,
# 2 jobs, nice 19. Alert-only: the loop logs pressure and rustc's RSS every 30 s and exits at pressure 2; it never kills the build.
set -u
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
LOCK=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
OUT=$SP/step4/chkbuild
mkdir -p "$OUT"
cd /Users/nathan/Source/choptuik-i1119-chk/hp
export RUSTFLAGS="-C target-cpu=native"
PATH=$HOME/Source/venv-md21/bin:$PATH
rm -rf "$OUT/dist" 2>/dev/null
(nice -n 19 lockf -k "$LOCK" env CARGO_BUILD_JOBS=2 maturin build --profile dev-o1 --features python \
   -i "$HOME/Source/venv-md21/bin/python" --out "$OUT/dist" > "$OUT/build.log" 2>&1; echo "exit $?" > "$OUT/build.done") &
BP=$!
echo "$(date -u +%H:%M:%S) started, waiting for the lock or the build" > "$OUT/watch.log"
while kill -0 $BP 2>/dev/null; do
  lvl=$(sysctl -n kern.memorystatus_vm_pressure_level)
  rss=$(ps -axo rss,comm | awk '/rustc/ {if ($1 > m) m = $1} END {printf "%.1f", m / 1048576}')
  echo "$(date -u +%H:%M:%S) pressure $lvl rustc_max_rss_gb $rss" >> "$OUT/watch.log"
  if [ "$lvl" -ge 2 ]; then echo "ALERT pressure $lvl"; tail -1 "$OUT/watch.log"; exit 3; fi
  sleep 30
done
echo "build ended: $(cat $OUT/build.done)"; tail -3 "$OUT/build.log"
