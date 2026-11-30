#!/bin/bash
# asm_dh.sh VARIANT RULES|base SRCBRANCH: worktree ~/Source/i1122/aw_VARIANT of SRCBRANCH with the rules applied, then the probe
# crate built with --emit asm for x64 (crates.io default, dispatch) and v3 (-C target-cpu=x86-64-v3). Deletes nothing.
R=$HOME/Source/i1122
cd $R/asm
V=$1; RULES=$2; BR=$3
W=$R/aw_$V
[ -d $W ] || git -C $R/md worktree add -q --detach $W $BR
if [ "$RULES" = base ]; then git -C $W checkout -q -- src; echo base > rules/aw_$V.count
else python3 make_variant.py $W rules/$RULES.json > rules/aw_$V.count 2>&1; fi
for TN in x64 v3; do
  FL="-Z unstable-options -C symbol-mangling-version=legacy"; [ $TN = v3 ] && FL="$FL -C target-cpu=x86-64-v3"
  D=$R/asm/run_${V}_$TN
  mkdir -p $D/src
  cat > $D/Cargo.toml <<EOT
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
  cp probe_src/lib.rs $D/src/lib.rs
  T0=$(date -u +%T)
  ( cd $D && nice -n 10 env RUSTC_BOOTSTRAP=1 CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$D/target RUSTFLAGS="--emit asm $FL" \
    cargo build --release --target x86_64-unknown-linux-gnu > build.log 2>&1 )
  echo "$V $TN exit $? start $T0 end $(date -u +%T)" >> builds_dh.txt
done
