#!/bin/sh
# rtbuild.sh : rtshoot with --cut (origin/wip/i1328-rt-large-d 4d9fae76a, exported to rtbuild/) -> rtshoot-n; the target folder is removed after
cd /Users/nathan/Source/out-1328s4/rtbuild/solver/rt/shoot || exit 1
export PATH="$HOME/.cargo/bin:$PATH" RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3 CARGO_TARGET_DIR=/Users/nathan/Source/out-1328s4/rtbuild/target
nice -n 10 caffeinate -is cargo build --release --locked
rc=$?
if [ $rc = 0 ]; then cp /Users/nathan/Source/out-1328s4/rtbuild/target/release/rtshoot /Users/nathan/Source/out-1328s4/rtshoot-n && mv /Users/nathan/Source/out-1328s4/rtbuild/target "$HOME/.Trash/1328s4-rt-target-$$"; fi
echo "rtbuild exit $rc $(date -u +%H:%M)"
