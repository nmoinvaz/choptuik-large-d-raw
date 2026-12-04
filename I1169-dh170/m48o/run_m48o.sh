#!/bin/bash
# #1169, t5's order B: the octo-double jet at M 48 (the truth the M 48 qd jets are read against), on a throwaway worktree of
# bump/multidouble-6.8 (c93191b2) with one change in hp/src/python.rs: Solver.residual_jet_o also at M 48, for 8 and 20
# coefficients (m48o.patch). Builds a wheel only (no install: the bump venv keeps its own hpkernel) under t5's stop rule,
# 60 min or 20 GB. Run inside the capped unit:
#   systemd-run --user --unit=i1169m48o --collect -p MemoryMax=20G -p MemorySwapMax=0 -p Nice=15 bash <abs path>/run_m48o.sh
WT=/home/nathan/Source/choptuik-1169-m48o
VENV=/home/nathan/Source/choptuik-1169-bump-venv
PKG=/home/nathan/Source/choptuik-1169-m48o-pkg
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$WT/hp" || exit 9
export VIRTUAL_ENV=$VENV PATH=$VENV/bin:$PATH
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6
export RUSTFLAGS="-C target-cpu=native"
CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
now() { date -u '+%F %T'; }
git -C "$WT" diff > "$OUT/m48o.patch"
{ echo "# $(now) UTC worktree $WT at $(git -C $WT rev-parse HEAD) plus m48o.patch, $(rustc --version), maturin $(maturin --version)"
  echo "# env: LTO=false CODEGEN_UNITS=16 JOBS=6 RUSTFLAGS=$RUSTFLAGS; cgroup memory.max $(cat $CG/memory.max); stop rule 60 min or 20 GB"; } > "$OUT/build.log"
( while :; do
    echo "$(now) current $(cat $CG/memory.current) peak $(cat $CG/memory.peak) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_kB $(ps -C rustc -o rss= | sort -n | tail -1)"
    sleep 30
  done ) >> "$OUT/mem.log" 2>&1 &
SAMP=$!
nice -n 15 /usr/bin/time -v timeout 3600 maturin build --profile release -i "$VENV/bin/python" --out "$WT/hp/dist" >> "$OUT/build.log" 2>&1
rc=$?
echo "# $(now) UTC build exit $rc; cgroup memory.peak $(cat $CG/memory.peak); oom events: $(grep -E '^(oom|oom_kill) ' $CG/memory.events | tr '\n' ' ')" >> "$OUT/build.log"
echo "build $rc" > "$OUT/exit_codes.txt"
echo "$(now) current $(cat $CG/memory.current) peak $(cat $CG/memory.peak) (build end)" >> "$OUT/mem.log"
kill $SAMP
if [ $rc -eq 0 ]; then
  mkdir -p "$PKG" && cd "$PKG" && python3 -m zipfile -e "$WT"/hp/dist/hpkernel-0.1.0-cp314-*.whl . && ls "$PKG" >> "$OUT/build.log"
  echo "unpack $?" >> "$OUT/exit_codes.txt"
fi
touch "$OUT/build.done"
