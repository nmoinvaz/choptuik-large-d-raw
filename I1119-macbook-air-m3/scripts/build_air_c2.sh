#!/bin/bash
# #1119 step 4, cut 2: the hp kernel with the allocator profile (features python,memprof; dev-o1) on macbook-air-m3: wip/i1119-mem
# (de60fa06, cut 1) plus the dd and qd tangents (Dun<N>, Qun<N>), over multidouble 5.2.0 with B+ (#222's relaxed forced inlining) merged
# into release/5.1 at 70ef52d (md_bplus, 1c75555). Same recipe as build_air.sh. Starts when no profile row runs, the memory pressure level is 1 and 8 GB are free. Alert-only: the build is never stopped from here;
# a sampler logs pressure, swap and rustc's RSS every 15 s, and an ALERT file appears at pressure level 4 (red), when I stop it by hand.
set -u
R=$HOME/Source/i1119
OUT=$R/raw/build_c2
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
PYV=$HOME/Source/i1122/venv   # t58's venv: only run, never modified
PY=$PYV/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_TARGET_DIR=$R/target_c2 PYO3_PYTHON=$PY PYTHONDONTWRITEBYTECODE=1
mkdir -p "$OUT" "$R/dist_c2"
# [patch] over the merged tree, not release/5.1: the tree is local, so nothing is fetched
gsed -i -E 's|^multidouble = \{ git = .*70ef52d.*\}$|multidouble = { path = "'$R'/md_bplus" }|' "$R/hp_c2/hp/Cargo.toml" 2>/dev/null || sed -i '' -E 's|^multidouble = \{ git = .*70ef52d.*\}$|multidouble = { path = "'$R'/md_bplus" }|' "$R/hp_c2/hp/Cargo.toml"
free_gb() { vm_stat | awk '/page size/{ps=$8} /Pages free/{f=$3} /Pages inactive/{i=$3} /Pages speculative/{s=$3} END{printf "%.1f", (f+i+s)*ps/1073741824}'; }
t0=$(date +%s)
while :; do
  pl=$(sysctl -n kern.memorystatus_vm_pressure_level)
  fg=$(free_gb)
  if [ "$pl" = 1 ] && awk -v a="$fg" 'BEGIN{exit !(a >= 8)}'; then break; fi
  [ $(( $(date +%s) - t0 )) -gt 7200 ] && { echo "not started: pressure $pl, free $fg GB for 2 h" > "$OUT/exit.txt"; exit 3; }
  sleep 30
done
{ date -u '+start %F %H:%M:%S UTC'; hostname; sw_vers -productVersion; rustc -V; cargo -V; $PYV/bin/maturin -V
  echo "hp tree: wip/i1119-mem de60fa06 + uncommitted cut 2 (rsync of the Mac worktree)"
  echo "form_s.rs sha256 $(shasum -a 256 $R/hp_c2/hp/src/form_s.rs | cut -c1-16)"
  grep -A1 '^\[patch' $R/hp_c2/hp/Cargo.toml | cut -c1-160
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS profile dev-o1 features python,memprof nice 10"
  uptime; echo "pressure $(sysctl -n kern.memorystatus_vm_pressure_level) free_gb $(free_gb) $(sysctl -n vm.swapusage)"; } > "$OUT/env.txt"
( while :; do
    rss=$(ps -axo rss,comm | awk '/rustc/ {s += $1} END {printf "%.2f", s / 1048576}')
    pl=$(sysctl -n kern.memorystatus_vm_pressure_level)
    echo "$(date -u +%H:%M:%S) pressure $pl free_gb $(free_gb) rustc_rss_gb $rss $(sysctl -n vm.swapusage | awk '{print "swap_used", $6}')"
    [ "$pl" -ge 4 ] && echo "ALERT build pressure $pl at $(date -u +%H:%M:%S)" >> "$R/raw/ALERT"
    sleep 15
  done > "$OUT/sample.log" ) &
SAMP=$!
cd "$R/hp_c2/hp" || exit 2
/usr/bin/time -l -o "$OUT/time.txt" nice -n 10 $PYV/bin/maturin build --profile dev-o1 --features python,memprof -i $PY --out "$R/dist_c2" > "$OUT/build.log" 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > "$OUT/exit.txt"; date -u '+end %F %H:%M:%S UTC' >> "$OUT/env.txt"
[ $rc = 0 ] || exit $rc
[ -e "$R/site_c2" ] && mv "$R/site_c2" "$HOME/.Trash/site_c2.$(date +%s)"
mkdir -p "$R/site_c2"
$PY -m zipfile -e "$(ls -t $R/dist_c2/hpkernel-*.whl | head -1)" "$R/site_c2/"
cp "$R/hp_c2/hp/python/hpkernel/__init__.py" "$R/hp_c2/hp/python/hpkernel/driver.py" "$R/site_c2/hpkernel/"
PYTHONPATH=$R/site_c2 $PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > "$OUT/site.txt" 2>&1
shasum -a 256 $R/dist_c2/hpkernel-*.whl > "$OUT/wheel.sha256"
echo done > "$R/raw/build_c2_done.txt"
