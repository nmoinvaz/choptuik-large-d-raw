#!/bin/bash
# #1119 PR: hp wheel of wip/i1119-cuts (multidouble =5.3.0 from crates.io) on the Mac, release-dev profile, native,
# behind the Mac's shared cargo lock (t5). Logs memory pressure and the biggest rustc RSS every 30 s; exits when the build
# ends or the pressure is yellow (2) or worse. It never kills the build; stopping is my decision.
set -u
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
LOCK=$(cat $SP/pr/lockpath.txt)
OUT=$SP/pr/macbuild
cd /Users/nathan/Source/choptuik-i1119-pr/hp
export RUSTFLAGS="-C target-cpu=native"
PATH=$HOME/Source/venv-md21/bin:$PATH
rm -rf "$OUT/dist" "$OUT/build.done" 2>/dev/null
(nice -n 19 lockf -k "$LOCK" env CARGO_BUILD_JOBS=2 maturin build --profile release-dev --features python \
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
