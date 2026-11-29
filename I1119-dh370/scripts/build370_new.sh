#!/bin/bash
# the new build again on dh370: the first one reused the ref's artifacts (hp_new's form_s.rs was older than the ref build's
# dep-info), so form_s.rs is touched. Same recipe as build370.sh. The first attempt's logs are kept as raw/build_new_reused.
R=$HOME/Source/i1119
PY=$R/venv/bin/python
export CARGO_BUILD_JOBS=4 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY
avail=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
[ "$avail" -ge 11 ] || { echo "available $avail GB under 11: not started" > $R/raw/build_not_started.txt; exit 2; }
tag=new; W=$R/hp_new; OUT=$R/raw/build_new
mv $OUT $R/raw/build_new_reused; mkdir -p $OUT; mv $R/dist_new $R/raw/dist_new_reused; mkdir -p $R/dist_new; mv $R/site_new $R/raw/site_new_reused
rm -f $R/raw/build_done.txt 2>/dev/null
touch $W/hp/src/form_s.rs
while :; do
  kb=$(ps -C rustc -o rss= | paste -sd+ | bc 2>/dev/null); kb=${kb:-0}
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_sum_kB $kb"
  sleep 15
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; echo "hp form_s.rs sha256 $(sha256sum $W/hp/src/form_s.rs | cut -c1-16)"
  echo "multidouble A: $(grep -m1 '^version' $R/md_A/Cargo.toml) path $(grep '^multidouble = { path' $W/hp/Cargo.toml)"
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS profile dev-o1 features python,memprof; form_s.rs touched"
  echo "nproc $(nproc) load $(cat /proc/loadavg)"; free -m | sed -n 2p; } > $OUT/env.txt
cd $W/hp
/usr/bin/time -v -o $OUT/time.txt nice -n 10 $R/venv/bin/maturin build --profile dev-o1 --features python,memprof -i $PY --out $R/dist_$tag > $OUT/build.log 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > $OUT/exit.txt; date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
[ $rc = 0 ] || exit $rc
mkdir -p $R/site_$tag
$PY -m zipfile -e "$(ls -t $R/dist_$tag/hpkernel-*.whl | head -1)" $R/site_$tag/
cp $W/hp/python/hpkernel/__init__.py $W/hp/python/hpkernel/driver.py $R/site_$tag/hpkernel/
PYTHONPATH=$R/site_$tag $PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
sha256sum $R/dist_$tag/hpkernel-*.whl > $OUT/wheel.sha256
S=hpkernel/_hpkernel.cpython-314-x86_64-linux-gnu.so
if cmp -s $R/site_ref/$S $R/site_new/$S; then echo "new .so equals ref .so: the build reused it" > $OUT/exit.txt; exit 3; fi
echo "new .so differs from ref .so" >> $OUT/exit.txt
echo done > $R/raw/build_done.txt
