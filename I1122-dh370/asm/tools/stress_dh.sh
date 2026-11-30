#!/bin/bash
# stress_dh.sh NAME RULES|base TIMEOUT_S: the variant (rules/RULES.json, or base) of ~/Source/i1122/md_bp, then the stress crate
# timed alone at -C target-cpu=native (dependencies built first, untimed). Appends to stress_dh.txt. Deletes nothing.
R=$HOME/Source/i1122
cd $R/asm
NAME=$1; RULES=$2; TO=$3
W=${W:-$R/md_bp}
if [ "$RULES" = base ]; then git -C $W checkout -q -- src; echo "base" > rules/$NAME.count
else python3 make_variant.py $W rules/$RULES.json > rules/$NAME.count 2>&1; fi
D=$R/asm/stress_$NAME
mkdir -p $D/src
cat > $D/Cargo.toml <<EOT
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
echo "// empty" > $D/src/lib.rs
export CARGO_TARGET_DIR=$D/target RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=2
( cd $D && nice -n 10 cargo build --release > build1.log 2>&1 )
cp stress_src/lib.rs $D/src/lib.rs
( cd $D && /usr/bin/time -v -o time.txt nice -n 10 timeout -s KILL $TO cargo build --release > build2.log 2>&1 )
E=$?
REAL=$(grep "Elapsed (wall" $D/time.txt | awk '{print $NF}')
RSS=$(grep "Maximum resident" $D/time.txt | awk '{print $NF}')
echo "$NAME exit $E wall $REAL rss_kB $RSS load $(cut -d' ' -f1 /proc/loadavg) $(cat rules/$NAME.count | head -1)" >> stress_dh.txt
