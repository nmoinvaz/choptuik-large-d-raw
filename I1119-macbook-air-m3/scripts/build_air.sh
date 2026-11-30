#!/bin/bash
# #1119 step 4: the hp kernel with the allocator profile (features python,memprof; dev-o1) on macbook-air-m3, cut 1 (--cols_in_flight) on
# branch wip/i1119-mem 2754a60e, over A's inlining plus the window (multidouble bc526d4 = test/inline-relax-window). Same recipe as
# build370_new.sh on dh370. Starts when the memory pressure level is 1 and 8 GB are free. Alert-only: the build is never stopped from here;
# a sampler logs pressure, swap and rustc's RSS every 15 s, and an ALERT file appears at pressure level 4 (red), when I stop it by hand.
set -u
R=$HOME/Source/i1119
OUT=$R/raw/build_cif
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
PYV=$HOME/Source/i1122/venv   # t58's venv: only run, never modified
PY=$PYV/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY PYTHONDONTWRITEBYTECODE=1
mkdir -p "$OUT" "$R/dist_cif"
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
  echo "hp tree: wip/i1119-mem $(git -C $R/repo rev-parse HEAD) + cif.patch $(shasum -a 256 $R/cif.patch | cut -c1-16)"
  echo "form_s.rs sha256 $(shasum -a 256 $R/repo/hp/src/form_s.rs | cut -c1-16)"
  grep -m1 '^multidouble = { git' $R/repo/hp/Cargo.toml | cut -c1-160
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
cd "$R/repo/hp" || exit 2
/usr/bin/time -l -o "$OUT/time.txt" nice -n 10 $PYV/bin/maturin build --profile dev-o1 --features python,memprof -i $PY --out "$R/dist_cif" > "$OUT/build.log" 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > "$OUT/exit.txt"; date -u '+end %F %H:%M:%S UTC' >> "$OUT/env.txt"
[ $rc = 0 ] || exit $rc
[ -e "$R/site_cif" ] && mv "$R/site_cif" "$HOME/.Trash/site_cif.$(date +%s)"
mkdir -p "$R/site_cif"
$PY -m zipfile -e "$(ls -t $R/dist_cif/hpkernel-*.whl | head -1)" "$R/site_cif/"
cp "$R/repo/hp/python/hpkernel/__init__.py" "$R/repo/hp/python/hpkernel/driver.py" "$R/site_cif/hpkernel/"
PYTHONPATH=$R/site_cif $PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > "$OUT/site.txt" 2>&1
shasum -a 256 $R/dist_cif/hpkernel-*.whl > "$OUT/wheel.sha256"
echo done > "$R/raw/build_done.txt"
