#!/bin/bash
# Build #1129's one-node-capable hpkernel from the worktree at 7ef20bd5 into a site directory.
# Needs maturin, the cargo registry and the git checkout of multidouble 09f1118 cached (CARGO_NET_OFFLINE).
set -uo pipefail
W=$HOME/Source/choptuik-1129
SITE=$HOME/Source/site_i1129_n1
PY=$HOME/venv-i1157/bin/python
MT=$HOME/venv-i1157/bin/maturin
source "$HOME/.cargo/env"
cd "$W/hp" || exit 2
export CARGO_BUILD_JOBS=2 CARGO_INCREMENTAL=0 CARGO_TARGET_DIR="$W/target" CARGO_NET_OFFLINE=true
export CARGO_PROFILE_RELEASE_STRIP=false RUSTFLAGS="-C target-cpu=native"
echo "build start $(date -u '+%Y-%m-%d %H:%M:%S') UTC; worktree $(git -C "$W" rev-parse HEAD)"
# watchdog: kill only this build if memory runs out
( while sleep 20; do
    a=$(vm_stat | awk '/Pages free/{f=$3} /Pages inactive/{i=$3} /Pages speculative/{s=$3} END{printf "%d",(f+i+s)*16384/1e6}')
    echo "$(date -u +%H:%M:%S) avail_MB $a" >> "$W/target/build_mem.log"
    if [ "$a" -lt 1500 ]; then pkill -f "$W/"; echo "WATCHDOG killed build at avail $a MB" >> "$W/target/build_mem.log"; fi
  done ) &
WD=$!
nice -n 10 "$MT" build --profile release -i "$PY" --out "$W/dist_n1" ; rc=$?
kill $WD 2>/dev/null
echo "maturin rc $rc $(date -u '+%H:%M:%S')"
[ $rc -eq 0 ] || exit $rc
rm -rf "$SITE"; mkdir -p "$SITE"
WHL=$(ls "$W"/dist_n1/hpkernel-0.1.0-cp314-*.whl)
"$PY" -m zipfile -e "$WHL" "$SITE"
cp "$W/hp/python/hpkernel/__init__.py" "$W/hp/python/hpkernel/driver.py" "$SITE/hpkernel/"
PYTHONPATH="$SITE" "$PY" -c "import hpkernel,sys; print(hpkernel.__file__, hpkernel.isa())"
echo "build done $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
