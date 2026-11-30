#!/bin/bash
# asm_build.sh WORKTREE VARIANT TARGETNAME [RUSTFLAGS...]: build the probe crate over a multidouble worktree for a
# target, emitting asm of every crate (RUSTFLAGS --emit asm). Fresh target dirs; nothing is deleted.
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
LOCK=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
W=$1; V=$2; TGT=$3; TN=$4; shift 4
D=$SP/asm/run_${V}_${TN}
mkdir -p "$D/src"
cat > "$D/Cargo.toml" <<EOT
[package]
name = "asmprobe"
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
cp "${PROBE:-$SP/asm/probe_src/lib.rs}" "$D/src/lib.rs"
T0=$(date -u +%T)
( cd "$D" && nice -n 10 lockf -k "$LOCK" env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR="$D/target" \
  RUSTFLAGS="--emit asm $*" \
  cargo build --release --target "$TGT" > "$D/build.log" 2>&1 )
echo "$V $TN exit $? start $T0 end $(date -u +%T)" >> "$SP/asm/builds.txt"
