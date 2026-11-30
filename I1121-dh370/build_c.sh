#!/bin/bash
# build_c.sh: one hp release build on dh370 for #1121 (c)'s scratch NTT kernel (d6c5a3b), t58's low-memory recipe (build_j.sh of #1122):
# LTO off, 16 codegen units, 4 jobs, nice 10, from an empty target dir, target-cpu=native. The wheel is unpacked into
# site_C. Stops the unit if the rustc processes together pass 25 GB. Output: raw/I1121-dh370/build_C/.
{
R=$HOME/Source/i1121
T=$HOME/Source/i1122
OUT=$R/raw/I1121-dh370/build_C
mkdir -p $OUT
cd $R/hp_C/hp
export PYO3_PYTHON=$T/venv/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_TARGET_DIR=$R/target_C
[ -e "$CARGO_TARGET_DIR" ] && { echo "$CARGO_TARGET_DIR exists" > $OUT/exit.txt; exit 2; }
[ -e $R/site_C ] && { echo "$R/site_C exists" > $OUT/exit.txt; exit 2; }
while :; do
  kb=$(ps -C rustc -o rss= | paste -sd+ | bc 2>/dev/null); kb=${kb:-0}
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_sum_kB $kb"
  if [ "$kb" -gt 26214400 ]; then echo "rustc over 25 GB, stopping" ; systemctl --user stop i1124-ntt-build.service; fi
  sleep 30
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; git -C .. rev-parse HEAD; grep '^multidouble = ' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS LTO=$CARGO_PROFILE_RELEASE_LTO CGU=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS"
  echo "nproc $(nproc) load $(cat /proc/loadavg)"; ps -eo pid,ni,pcpu,rss,args --sort=-pcpu | head -8 | cut -c1-150; } > $OUT/env.txt
/usr/bin/time -v -o $OUT/time.txt nice -n 10 $T/venv/bin/maturin build --release -i $T/venv/bin/python --out $R/dist_C > $OUT/build.log 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > $OUT/exit.txt
date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
if [ $rc = 0 ]; then
  mkdir -p $R/site_C
  $T/venv/bin/python -m zipfile -e "$(ls -t $R/dist_C/hpkernel-*.whl | head -1)" $R/site_C/
  PYTHONPATH=$R/site_C $T/venv/bin/python -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
  sha256sum $R/dist_C/hpkernel-*.whl > $OUT/wheel.sha256
fi
exit
}
