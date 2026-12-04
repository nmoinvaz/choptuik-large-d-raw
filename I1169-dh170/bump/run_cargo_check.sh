#!/bin/bash
# CI's hp job (build.yml): cargo check --locked of hp with all targets, and of hp/modecount_cx.
WT=/home/nathan/Source/choptuik-1169-bump
OUT=$(cd "$(dirname "$0")" && pwd)
export CARGO_BUILD_JOBS=4
cd "$WT" || exit 9
/usr/bin/time -v nice -n 15 cargo check --locked --all-targets --manifest-path hp/Cargo.toml > "$OUT/cargo_check_hp.log" 2>&1
echo "cargo_check_hp $?" >> "$OUT/cargo_check_exit.txt"
(cd hp/modecount_cx && /usr/bin/time -v nice -n 15 cargo check --locked > "$OUT/cargo_check_cx.log" 2>&1)
echo "cargo_check_cx $?" >> "$OUT/cargo_check_exit.txt"
