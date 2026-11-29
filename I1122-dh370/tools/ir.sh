#!/bin/bash
# ir.sh <variant: base|A|B>
# hp's LLVM IR at opt-level 0 (forced inlining still runs there), one .ll per codegen unit, then ir_sizes.py's per-define
# line counts (#1122). Same recipe as build.sh otherwise (16 codegen units, 4 jobs, nice 10, target-cpu=native).
# The .ll files stay in target_<v>_ir/ until the sizes are read; they are not kept in the raw folder.
{
V=$1
R=$HOME/Source/i1122
OUT=$R/raw/I1122-dh370/ir_$V
mkdir -p $OUT
cd $R/hp_$V/hp
export PYO3_PYTHON=$R/venv/bin/python
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_PROFILE_RELEASE_OPT_LEVEL=0 CARGO_PROFILE_RELEASE_DEBUG=0
export CARGO_TARGET_DIR=$R/target_${V}_ir
[ -e "$CARGO_TARGET_DIR" ] && { echo "$CARGO_TARGET_DIR exists" > $OUT/exit.txt; exit 2; }
while :; do
  echo "$(date -u +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_kB $(ps -C rustc -o rss= | sort -nr | head -1 | tr -d ' ')"
  sleep 15
done > $OUT/sample.log &
SAMP=$!
{ date -u '+start %F %H:%M:%S UTC'; rustc -V; git -C .. rev-parse HEAD; grep '^multidouble = ' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS CGU=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS opt-level=0"; } > $OUT/env.txt
/usr/bin/time -v -o $OUT/time.txt nice -n 10 cargo rustc --release --lib --features python -- --emit=llvm-ir > $OUT/build.log 2>&1
rc=$?
kill $SAMP
echo "exit $rc" > $OUT/exit.txt
date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
if [ $rc = 0 ]; then
  find $CARGO_TARGET_DIR -name 'hpkernel*.ll' -printf '%s %p\n' > $OUT/ll_files.txt
  nice -n 10 python3 -I $R/raw/I1122-dh370/tools/ir_sizes.py $OUT/sizes.json $(find $CARGO_TARGET_DIR -name 'hpkernel*.ll') --top 20 > $OUT/sizes.txt 2>&1
  echo "sizes exit $?" >> $OUT/exit.txt
fi
exit
}
