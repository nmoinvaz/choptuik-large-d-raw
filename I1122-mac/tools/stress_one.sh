#!/bin/bash
# stress_one.sh WORKTREE VARIANT TARGET TN TIMEOUT_S [RUSTFLAGS...]: dependencies first (untimed), then the stress crate alone,
# timed (wall, max RSS), under gtimeout. Appends "V TN exit E real S s rss B bytes" to stress.txt (exit 124 = timeout).
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
LOCK=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
W=$1; V=$2; TGT=$3; TN=$4; TO=$5; shift 5
D=$SP/asm/stress_${V}_${TN}
mkdir -p "$D/src"
cat > "$D/Cargo.toml" <<EOT
[package]
name = "stressprobe"
version = "0.0.0"
edition = "2021"
[lib]
crate-type = ["rlib"]
path = "src/lib.rs"
[dependencies]
multidouble = { path = "$W" }
[profile.release]
opt-level = 3
codegen-units = 1
debug = false
[workspace]
EOT
echo "// empty" > "$D/src/lib.rs"
export CARGO_TARGET_DIR="$D/target"
( cd "$D" && nice -n 10 lockf -k "$LOCK" env CARGO_BUILD_JOBS=2 RUSTFLAGS="--emit asm $*" cargo build --release --target "$TGT" > "$D/build1.log" 2>&1 )
cp "$SP/asm/stress_src/lib.rs" "$D/src/lib.rs"
( cd "$D" && nice -n 10 lockf -k "$LOCK" /usr/bin/time -l gtimeout -s KILL "$TO" env CARGO_BUILD_JOBS=2 RUSTFLAGS="--emit asm $*" cargo build --release --target "$TGT" > "$D/build2.log" 2> "$D/time.txt" )
E=$?
REAL=$(grep -E "^ +[0-9.]+ +real" "$D/time.txt" | awk '{print $1}')
RSS=$(grep "maximum resident set size" "$D/time.txt" | awk '{print $1}')
echo "$V $TN exit $E real $REAL s rss $RSS bytes" >> "$SP/asm/stress.txt"
