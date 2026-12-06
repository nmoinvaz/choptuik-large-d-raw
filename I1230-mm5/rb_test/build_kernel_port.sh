#!/bin/bash
# Build the hp kernel of wip/i1129-port (c208f3824: multishoot 5.3.2, multidouble 6.9.0, multisolver 0.3.1) into its own site,
# with the recipe of build_kernel.sh (native release, 2 jobs, no incremental, strip off). The crates are in the cargo cache.
set -uo pipefail
W=$HOME/Source/choptuik-1129-port
SITE=$HOME/Source/site_i1129_port
PY=$HOME/venv-i1157/bin/python
MT=$HOME/venv-i1157/bin/maturin
source "$HOME/.cargo/env"
cd "$W/hp" || exit 2
mkdir -p "$W/target"
export CARGO_BUILD_JOBS=2 CARGO_INCREMENTAL=0 CARGO_TARGET_DIR="$W/target" CARGO_NET_OFFLINE=true
export CARGO_PROFILE_RELEASE_STRIP=false RUSTFLAGS="-C target-cpu=native"
echo "build start $(date -u '+%Y-%m-%d %H:%M:%S') UTC; worktree $(git -C "$W" rev-parse HEAD)"
( while sleep 20; do
    a=$(vm_stat | awk '/Pages free/{f=$3} /Pages inactive/{i=$3} /Pages speculative/{s=$3} END{printf "%d",(f+i+s)*16384/1e6}')
    echo "$(date -u +%H:%M:%S) avail_MB $a" >> "$W/target/build_mem.log"
    if [ "$a" -lt 1500 ]; then pkill -f "$W/"; echo "WATCHDOG killed build at avail $a MB" >> "$W/target/build_mem.log"; fi
  done ) &
WD=$!
nice -n 10 "$MT" build --profile release -i "$PY" --out "$W/dist_port" ; rc=$?
kill $WD 2>/dev/null
echo "maturin rc $rc $(date -u '+%H:%M:%S')"
[ $rc -eq 0 ] || exit $rc
rm -rf "$SITE"; mkdir -p "$SITE"
WHL=$(ls "$W"/dist_port/hpkernel-*-cp314-*.whl)
"$PY" -m zipfile -e "$WHL" "$SITE"
cp "$W/hp/python/hpkernel/__init__.py" "$W/hp/python/hpkernel/driver.py" "$SITE/hpkernel/"
PYTHONPATH="$SITE" "$PY" -c "import hpkernel,sys; print(hpkernel.__file__, hpkernel.isa())"
echo "build done $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
