#!/bin/bash
# hp PR (wip/i1119-cuts, multidouble =5.3.0 from crates.io, no [patch]) native build on dh370: profile release-dev, feature
# python, 2 jobs, nice 10, one build, --locked. Alert-only: the sampler logs available memory and the rustc sum and never
# stops anything. Output under ~/Source/i1119/raw/build_pr/; the wheel's site in ~/Source/i1119/site_pr.
R=$HOME/Source/i1119
PY=$R/venv/bin/python
W=$R/hp_pr
OUT=$R/raw/build_pr
export CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$R/target_pr PYO3_PYTHON=$PY
avail=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
[ "$avail" -ge 11 ] || { echo "available $avail GB under 11: not started" > $R/raw/build_pr_not_started.txt; exit 2; }
mkdir -p $OUT $R/dist_pr
grep -q '^multidouble = "=5.3.0"' $W/hp/Cargo.toml || { echo "pin not 5.3.0" > $R/raw/build_pr_not_started.txt; exit 2; }
grep -q '^\[patch' $W/hp/Cargo.toml && { echo "patch present" > $R/raw/build_pr_not_started.txt; exit 2; }
while :; do
  kb=$(ps -C rustc -o rss= | paste -sd+ | bc 2>/dev/null); kb=${kb:-0}
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_sum_kB $kb"
  sleep 15
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; echo "hp form_s.rs sha256 $(sha256sum $W/hp/src/form_s.rs | cut -c1-16)"
  grep -n '^multidouble' $W/hp/Cargo.toml | cut -c1-40; grep -A1 'name = "multidouble"' $W/hp/Cargo.lock | tr '\n' ' '; echo
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS profile release-dev features python"
  echo "nproc $(nproc) load $(cat /proc/loadavg)"; free -m | sed -n 2p; } > $OUT/env.txt
cd $W/hp
/usr/bin/time -v -o $OUT/time.txt nice -n 10 $R/venv/bin/maturin build --profile release-dev --features python --locked -i $PY --out $R/dist_pr > $OUT/build.log 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > $OUT/exit.txt; date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
[ $rc = 0 ] || exit $rc
mkdir -p $R/site_pr
$PY -m zipfile -e "$(ls -t $R/dist_pr/hpkernel-*.whl | head -1)" $R/site_pr/
cp $W/hp/python/hpkernel/__init__.py $W/hp/python/hpkernel/driver.py $R/site_pr/hpkernel/
PYTHONPATH=$R/site_pr $PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
sha256sum $R/dist_pr/hpkernel-*.whl > $OUT/wheel.sha256
echo done > $R/raw/build_pr_done.txt
