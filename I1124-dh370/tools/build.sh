#!/bin/bash
# #1124: one hp release build on dh370, t58's low-memory recipe (build_j.sh of #1122, build_n.sh of #1121): LTO off,
# 16 codegen units, 4 jobs, nice 10, target-cpu=native. build.sh NAME REV builds REV of ~/Source/i1124/code into
# dist_NAME and unpacks the wheel into site_NAME. The target dir is shared by the builds, so the dependencies are built
# once; the hp crate is rebuilt each time. Stops the unit if the rustc processes together pass 25 GB.
# Output: raw/I1124-dh370/build_NAME/.
{
NAME=$1 REV=$2
R=$HOME/Source/i1124
T=$HOME/Source/i1122
OUT=$R/raw/I1124-dh370/build_$NAME
mkdir -p $OUT
[ -e $R/site_$NAME ] && { echo "$R/site_$NAME exists" > $OUT/exit.txt; exit 2; }
git -C $R/code fetch -q origin && git -C $R/code checkout -q --detach $REV || { echo "checkout $REV failed" > $OUT/exit.txt; exit 2; }
cd $R/code/hp
export PYO3_PYTHON=$T/venv/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_TARGET_DIR=$R/target
while :; do
  kb=$(ps -C rustc -o rss= | paste -sd+ | bc 2>/dev/null); kb=${kb:-0}
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_sum_kB $kb"
  if [ "$kb" -gt 26214400 ]; then echo "rustc over 25 GB, stopping"; systemctl --user stop i1124-build-$NAME.service; fi
  sleep 30
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; git -C .. rev-parse HEAD; grep '^multidouble = ' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS LTO=$CARGO_PROFILE_RELEASE_LTO CGU=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS"
  echo "nproc $(nproc) load $(cat /proc/loadavg)"; ps -eo pid,ni,pcpu,rss,args --sort=-pcpu | head -8 | cut -c1-150; } > $OUT/env.txt
/usr/bin/time -v -o $OUT/time.txt nice -n 10 $T/venv/bin/maturin build --release -i $T/venv/bin/python --out $R/dist_$NAME > $OUT/build.log 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > $OUT/exit.txt
date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
if [ $rc = 0 ]; then
  mkdir -p $R/site_$NAME
  $T/venv/bin/python -m zipfile -e "$(ls -t $R/dist_$NAME/hpkernel-*.whl | head -1)" $R/site_$NAME/
  PYTHONPATH=$R/site_$NAME $T/venv/bin/python -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
  sha256sum $R/dist_$NAME/hpkernel-*.whl > $OUT/wheel.sha256
fi
exit
}
