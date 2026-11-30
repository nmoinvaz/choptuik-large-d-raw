#!/bin/bash
# build.sh <variant: base|A|B> <mode: plain|instr>
# One hp release build on dh370, the low-memory recipe (LTO off, 16 codegen units, 4 jobs, nice 10), from an empty
# target dir. plain: maturin build, then the wheel unpacked into site_<variant>. instr: cargo rustc of hpkernel alone
# with -Z time-passes and -Z print-mono-items=lazy (measurement only, no wheel). Output: raw/I1122-dh370/build_<v>_<mode>/.
{
V=$1; M=$2
R=$HOME/Source/i1122
OUT=$R/raw/I1122-dh370/build_${V}_${M}
mkdir -p $OUT
cd $R/hp_$V/hp
export PYO3_PYTHON=$R/venv/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=${JOBS:-4} CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_TARGET_DIR=$R/target_${V}_${M}
[ -e "$CARGO_TARGET_DIR" ] && { echo "$CARGO_TARGET_DIR exists" > $OUT/exit.txt; exit 2; }
while :; do
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_kB $(ps -C rustc -o rss= | sort -nr | head -1 | tr -d ' ')"
  sleep 30
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; uname -r; rustc -V; cargo -V; git -C .. rev-parse HEAD; grep '^multidouble = ' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS LTO=$CARGO_PROFILE_RELEASE_LTO CGU=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS"
  echo "nproc $(nproc) load $(cat /proc/loadavg)"; ps -eo pid,ni,pcpu,rss,args --sort=-pcpu | head -6 | cut -c1-150; } > $OUT/env.txt
if [ "$M" = plain ]; then
  /usr/bin/time -v -o $OUT/time.txt nice -n 10 $R/venv/bin/maturin build --release -i $R/venv/bin/python --out $R/dist_$V > $OUT/build.log 2>&1
  rc=$?
else
  RUSTC_BOOTSTRAP=1 /usr/bin/time -v -o $OUT/time.txt nice -n 10 cargo rustc --release --lib --features python -- \
    -Z time-passes -Z print-mono-items=y > $OUT/build.stdout 2> $OUT/build.stderr
  rc=$?
fi
kill $SAMP
echo "exit $rc" > $OUT/exit.txt
date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
if [ $rc = 0 ] && [ "$M" = plain ]; then
  mkdir -p $HOME/.local/share/Trash/files
  [ -e $R/site_$V ] && mv $R/site_$V $HOME/.local/share/Trash/files/site_${V}_$(date +%s)
  mkdir -p $R/site_$V
  $R/venv/bin/python -m zipfile -e "$(ls -t $R/dist_$V/hpkernel-*.whl | head -1)" $R/site_$V/
  PYTHONPATH=$R/site_$V $R/venv/bin/python -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
  sha256sum $R/dist_$V/hpkernel-*.whl > $OUT/wheel.sha256
fi
[ -f $OUT/build.stdout ] && gzip -9 $OUT/build.stdout
exit
}
