#!/bin/bash
# #1119: wait for 35 GB of memory, build hp (release-dev) on the profiling multidouble (path dependency), profile one
# residual of the D 50000 state at ks 21000 and at ks 27918 on 4 threads at nice 19
set -u
R=$HOME/Source/i1119-run
W=$HOME/Source/choptuik-i1119
PY=$HOME/Source/venv-i1058/bin/python
STATE=$HOME/Source/choptuik-large-d-raw-1088a-live/I1098-dh610/ladder/D50000/jump/start_kc260.npz
mkdir -p "$R"/dump21000 "$R"/dump27918 "$R"/dist "$R"/site
echo "$(date -u '+%F %T') waiting for 35 GB available" > "$R/status"
while [ "$(free -g | awk '/^Mem:/{print $7}')" -lt 35 ]; do sleep 60; done
echo "$(date -u '+%F %T') build start" >> "$R/status"
cd "$W/hp" || exit 1
sed -i 's|^multidouble = { git = .*|multidouble = { path = "/home/nathan/Source/multidouble-i1119" }|' Cargo.toml
grep -n '^multidouble = { path' Cargo.toml >> "$R/status"
CARGO_BUILD_JOBS=2 nice -n 19 "$HOME/Source/venv-i1058/bin/maturin" build --profile release-dev -i "$PY" --out "$R/dist" > "$R/build.log" 2>&1
echo "$(date -u '+%F %T') build exit $?" >> "$R/status"
WHL=$(ls -t "$R"/dist/hpkernel-*.whl | head -1)
[ -n "$WHL" ] || { echo "no wheel" >> "$R/status"; exit 1; }
"$PY" -m zipfile -e "$WHL" "$R/site/"
cp "$W/hp/python/hpkernel/__init__.py" "$W/hp/python/hpkernel/driver.py" "$R/site/hpkernel/"
touch "$R/BUILT"
for ks in 21000 27918; do
  echo "$(date -u '+%F %T') profile ks $ks start" >> "$R/status"
  MD_SERIES_PROFILE=1 MD_SERIES_DUMP="$R/dump$ks" HP_HORIZON_RELAXED=1 PYTHONPATH="$R/site" \
    nice -n 19 "$PY" "$R/ks_time.py" "$STATE" "$ks" --threads 4 --parts 8 --kc 260 > "$R/profile_ks$ks.log" 2>&1
  echo "$(date -u '+%F %T') profile ks $ks exit $?" >> "$R/status"
  touch "$R/PROF$ks"
done
touch "$R/DONE"
