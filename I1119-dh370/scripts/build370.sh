#!/bin/bash
# #1119 step 3 on dh370: the ref build (aaf596f5's form_s.rs) and then the new build (e94cc905's, the two-slot rings), both over
# multidouble A at 1613695a, profile dev-o1 with features python,memprof as on win2. 4 jobs, nice 10, one build at a time,
# one target dir. Alert-only: the sampler logs available memory and the rustc sum and never stops anything. Output under
# ~/Source/i1119/raw/build_<tag>/. Start only with available memory of at least 11 GB.
R=$HOME/Source/i1119
PY=$R/venv/bin/python
export CARGO_BUILD_JOBS=4 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY
avail=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
[ "$avail" -ge 11 ] || { echo "available $avail GB under 11: not started" > $R/raw/build_not_started.txt; exit 2; }
[ -e $R/hp_new ] || { cp -r $R/hp_mem $R/hp_new; cp $R/form_s_new.rs $R/hp_new/hp/src/form_s.rs; }
for tag in ref new; do
  W=$R/hp_$([ $tag = ref ] && echo mem || echo new)
  OUT=$R/raw/build_$tag; mkdir -p $OUT $R/dist_$tag
  while :; do
    kb=$(ps -C rustc -o rss= | paste -sd+ | bc 2>/dev/null); kb=${kb:-0}
    echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_sum_kB $kb"
    sleep 15
  done > $OUT/sample.log &
  SAMP=$!
  { date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; echo "hp form_s.rs sha256 $(sha256sum $W/hp/src/form_s.rs | cut -c1-16)"
    echo "multidouble A: $(grep -m1 '^version' $R/md_A/Cargo.toml) path $(grep '^multidouble = { path' $W/hp/Cargo.toml)"
    echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS profile dev-o1 features python,memprof"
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
done
echo done > $R/raw/build_done.txt
